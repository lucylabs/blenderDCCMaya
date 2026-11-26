"""Shared by the Maya and Blender runners (plain Python, no Maya or Blender imports).

A scenario is a .py file of maya.cmds code. Its header is the module docstring (description) and an optional
``PARITY = {...}`` dict (issues, tolerance overrides, notes). Module-level variables whose names start with ``out_``
are the scenario's query results (xform -q, keyframe -q, ...): they are saved in the JSON and compared too.
"""

import ast
import datetime
import json
import os
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
SCENARIOS = os.path.join(HERE, "scenarios")
GOLDEN = os.path.join(HERE, "golden")
# PARITY_OUT: a private folder for Blender results (parallel agents); the official run uses parity/out
OUT = os.environ.get("PARITY_OUT") or os.path.join(HERE, "out")

# Maya's startup cameras (never dumped)
STARTUP_CAMERAS = ("persp", "top", "front", "side")

# shape attributes dumped for some shape types (getAttr <shape>.<attr>)
SHAPE_ATTRS = {
    "camera": ["focalLength", "horizontalFilmAperture", "verticalFilmAperture", "nearClipPlane", "farClipPlane",
               "orthographic", "orthographicWidth", "centerOfInterest", "lensSqueezeRatio", "fStop",
               "focusDistance", "filmFit"],
    "locator": ["localPosition", "localScale"],
    "pointLight": ["intensity", "color", "decayRate", "emitDiffuse", "emitSpecular"],
    "spotLight": ["intensity", "color", "decayRate", "coneAngle", "penumbraAngle", "dropoff"],
    "directionalLight": ["intensity", "color"],
    "areaLight": ["intensity", "color", "decayRate"],
    "ambientLight": ["intensity", "color", "ambientShade"],
}

ROTATE_ORDERS = ["xyz", "yzx", "zxy", "xzy", "yxz", "zyx"]


class Unsupported(Exception):
    """A maya.cmds command the Blender side does not have."""

    def __init__(self, command):
        Exception.__init__(self, command)
        self.command = command


def scenario_files(pattern=None):
    names = sorted(f[:-3] for f in os.listdir(SCENARIOS) if f.endswith(".py") and not f.startswith("_"))
    if pattern:
        pats = pattern.split(",")
        names = [n for n in names if any(p in n for p in pats)]
    return [(n, os.path.join(SCENARIOS, n + ".py")) for n in names]


def header(path):
    """(description, PARITY dict) read without running the file."""
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    desc = ast.get_docstring(tree) or ""
    parity = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "PARITY" for t in node.targets):
            parity = ast.literal_eval(node.value)
    return desc, parity


def jsonable(v):
    """Query results as JSON (tuples -> lists, numbers as float, unknown objects as repr)."""
    if isinstance(v, bool) or v is None or isinstance(v, str):
        return v
    if isinstance(v, int):
        return v
    if isinstance(v, float):
        return v
    if isinstance(v, (list, tuple)):
        return [jsonable(x) for x in v]
    if isinstance(v, dict):
        return {str(k): jsonable(x) for k, x in v.items()}
    try:
        return float(v)
    except Exception:
        pass
    try:
        return [jsonable(x) for x in v]
    except Exception:
        return repr(v)


def run_scenario(path, before=None):
    """Exec the scenario. Returns (globals, info) with info = {status, error, unsupported}."""
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    g = {"__name__": "__parity__", "__file__": path}
    info = {"status": "ok", "error": None, "unsupported": []}
    if before:
        before(g)
    try:
        exec(compile(src, path, "exec"), g)
    except Unsupported as ex:
        info["status"] = "unsupported"
        info["unsupported"].append(ex.command)
    except Exception as ex:
        cmd = getattr(ex, "parity_unsupported", None)
        if cmd is None and isinstance(ex, TypeError) and "Invalid flag" in str(ex):
            cmd = str(ex)          # the command exists but not with this flag
        if cmd:
            info["status"] = "unsupported"
            info["unsupported"].append(cmd)
        else:
            info["status"] = "error"
            tb = traceback.format_exc()
            info["error"] = tb.strip().splitlines()[-1]
            info["traceback"] = tb
    return g, info


def outputs(g):
    return {k: jsonable(v) for k, v in sorted(g.items()) if k.startswith("out_")}


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, sort_keys=False)
        fh.write("\n")


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


# --- file interop (scenarios 300+): PARITY["import"] / PARITY["reexport"] ---------------------------------------------
# PARITY["import"]: formats Maya exports the scenario's scene to (parity/files/<name>.<ext>, written by run_maya.py);
#   the Blender side then imports each file through the kit's File > Import (Maya preset) instead of running the
#   maya.cmds body, and the result is compared with the golden as row "<name>@<fmt>". A string "files/<x>.fbx" is
#   also accepted (one format). The scenario's own shim run (row "<name>") still happens unless PARITY["io_only"].
# PARITY["reexport"]: formats the kit exports after the shim run (File > Export All, Maya preset) to
#   out/reexport/<name>.<ext>; run_maya.py --reimport imports each into a fresh Maya scene and dumps
#   out_reimport/<name>@<fmt>.json, compared with the golden as row "<name>@re-<fmt>".
# PARITY["io_skip"]: {fmt or "*": [section, ...]} extra sections left out of the io rows (see compare.IO_SKIP).
FILES = os.path.join(HERE, "files")
REEXPORT = os.path.join(OUT, "reexport")
OUT_REIMPORT = os.path.join(HERE, "out_reimport")
IO_EXT = {"fbx": ".fbx", "obj": ".obj", "abc": ".abc", "usd": ".usda", "ma": ".ma"}


def import_formats(parity):
    v = parity.get("import") or []
    if isinstance(v, str):
        v = [os.path.splitext(v)[1].lstrip(".").lower()]
    return [f for f in v if f in IO_EXT]


def reexport_formats(parity):
    v = parity.get("reexport") or []
    if isinstance(v, str):
        v = [v]
    return [f for f in v if f in IO_EXT]


def import_file(name, fmt):
    return os.path.join(FILES, name + IO_EXT[fmt])


def reexport_file(name, fmt, roundtrip=False):
    """The kit's export after the shim run, or (``roundtrip``) after the kit's import of Maya's FBX (used when the
    shim run can't build the scene: Maya -> FBX -> kit -> kit export -> Maya)."""
    return os.path.join(REEXPORT, name + ("@rt" if roundtrip else "") + IO_EXT[fmt])
