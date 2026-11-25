# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity coverage batch 13 (parity scenarios 2000-2148; values from Maya 2027.3):

- File > Set Project / Project Window: ``workspace`` (-newWorkspace, -openWorkspace, -saveWorkspace, -query
  -rootDirectory, -fileRule, -fileRuleEntry); the project is the session's, its rules are written to and read
  from the folder's ``workspace.mel`` like Maya's. File > Open Scene starts with nothing selected (Maya doesn't
  bring the saved selection back).
- Display > Grid (``grid -toggle`` and -size / -spacing / -divisions kept for -query; the toggle shows / hides the
  floor grid of every 3D View).
- Edit > Transfer Attribute Values (the first selected object's keyable values onto the others that have them),
  Edit > Delete All by Type > Sounds (``createNode audio`` without a file is a data node here).
- Modify > Evaluate Nodes > Particles / Rigid Bodies / Snapshots / Fluids (Disable* / Enable*: the kit's
  ``Scene.allset_eval`` switches), Modify > Snap Align Objects > Position Along Curve (defaults: the selected
  objects spread evenly from the curve's start to its end, the curve selected last), ``snapshot -name``
  (``<name>Group``).
- Deform > Hide Intermediate Objects, Deform > Mirror Deformer Weights (``copyDeformerWeights``: -mirrorMode
  YZ / XY / XZ, -mirrorInverse, or -noMirror by closest point), Deform > Export / Import Weights
  (``deformerWeights``: Maya's XML layout, import by point index), ``nonLinear -edit`` (the deformer's
  attributes), Shape Editor > Shapes > Reset (``blendShape -e -resetTargetDelta``).
- Graph Editor > Edit > Change / Remove Curve Color (an animCurve's ``useCurveColor`` / ``curveColor`` = the
  F-Curve's custom colour).
- Visualize > Time Slider Bookmarks: ``timeSliderBookmark`` data nodes (name, timeRangeStart / Stop, color,
  shown as timeline markers) and Next / Previous / Frame / Frame Next / Frame Previous Bookmark, Create (the
  playback range).
- ``polyCrease -q`` reads -1 where no crease is set (like Maya), ``polyNormalizeUV`` on UVs (their faces),
  ``joint -e -component -p`` (the joint moves, its children stay), ``AbcExport -sl`` (the selected objects),
  ``AbcImport -mode open`` (a new scene first) and AbcImport keeping the selection.

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import os
import xml.etree.ElementTree as ET

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["createNode", "getAttr", "setAttr", "ls", "nodeType", "objExists", "delete", "file", "snapshot",
            "nonLinear", "blendShape", "polyCrease", "polyNormalizeUV", "joint", "AbcExport", "AbcImport",
            "rigidBody"]
_RUNTIME = ["TransferAttributeValues", "DeleteAllSounds", "DisableParticles", "EnableParticles",
            "DisableRigidBodies", "EnableRigidBodies", "DisableSnapshots", "EnableSnapshots", "DisableFluids",
            "EnableFluids", "PositionAlongCurve", "HideIntermediateObjects", "NextTimeSliderBookmark",
            "PreviousTimeSliderBookmark", "FrameTimeSliderBookmark", "FrameNextTimeSliderBookmark",
            "FramePreviousTimeSliderBookmark", "QuickCreateTimeSliderBookmark"]
__all__ = _WRAPPED + _RUNTIME + ["workspace", "grid", "copyDeformerWeights", "deformerWeights"]
MEL_PROCS = ()

_BASE = {}
NODES_PROP = "allset_cov13_nodes"       # scene: {name: {"type": ..., attrs}} (timeSliderBookmark, audio without file)
GRID_PROP = "allset_cov13_grid"         # scene: {"toggle", "size", "spacing", "divisions"}
MARKER_TAG = "bm:"                      # timeline markers standing for bookmarks: "bm:<node>"


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


# --- data nodes: timeSliderBookmark, audio without a file ----------------------------------------------------------

_BM_DEFAULTS = {"name": "", "timeRangeStart": 0.0, "timeRangeStop": 0.0, "color": [0.0, 0.0, 0.0], "priority": 0}
_TYPES = {"timeSliderBookmark": _BM_DEFAULTS, "audio": {"offset": 0.0, "filename": "", "mute": False}}


def _nodes(create=False):
    scene = bpy.context.scene
    if NODES_PROP not in scene:
        if not create:
            return {}
        scene[NODES_PROP] = {}
    return scene[NODES_PROP]


def _node(name):
    rec = _nodes().get(str(name).rsplit("|", 1)[-1])
    return rec.to_dict() if hasattr(rec, "to_dict") else rec


def _store(name, rec):
    _nodes(create=True)[name] = rec
    if rec.get("type") == "timeSliderBookmark":
        _sync_marker(name, rec)


def _unique(stem):
    from .cmds_nodes import unique_node_name
    name = unique_node_name(stem)
    while name in _nodes():
        name = unique_node_name(name[:-1] + str(int(name[-1]) + 1) if name[-1].isdigit() else name + "1")
    return name


def _sync_marker(name, rec):
    """A timeline marker at the bookmark's start, so it shows on the Timeline (Blender has no ranges there)."""
    markers = bpy.context.scene.timeline_markers
    tag = MARKER_TAG + name
    m = markers.get(tag)
    if rec is None:
        if m is not None:
            markers.remove(m)
        return
    frame = int(round(float(rec.get("timeRangeStart", 0.0))))
    if m is None:
        m = markers.new(tag, frame=frame)
    m.frame = frame


def bookmarks():
    """[(name, start, stop)] of the scene's time slider bookmarks, by start time."""
    out = []
    for name, rec in _nodes().items():
        if rec.get("type") == "timeSliderBookmark":
            out.append((name, float(rec.get("timeRangeStart", 0.0)), float(rec.get("timeRangeStop", 0.0))))
    return sorted(out, key=lambda b: (b[1], b[2], b[0]))


def createNode(*args, **kwargs):
    """``createNode``; also ``timeSliderBookmark`` and ``audio`` (no file: a data node)."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in _TYPES:
        f = _Flags("createNode", kwargs)
        name = f.get("name", "n")
        f.get("skipSelect", "ss", False)
        f.get("shared", "s", False)
        f.done()
        typ = types[0]
        node = _unique(str(name) if name else typ + "1")
        rec = {"type": typ}
        rec.update({k: (list(v) if isinstance(v, list) else v) for k, v in _TYPES[typ].items()})
        _store(node, rec)
        return node
    return _BASE["createNode"](*args, **kwargs)


def _data_plug(plug):
    text = str(plug)
    if "." not in text:
        return None
    node, attr = text.rsplit("|", 1)[-1].split(".", 1)
    rec = _node(node)
    if rec is None:
        return None
    if attr not in _TYPES[rec["type"]]:
        raise RuntimeError(f"No attribute '{attr}' on {node} ({rec['type']})")
    return node, rec, attr


def _curve_plug(plug):
    """(F-curve, attribute) for ``<animCurve>.useCurveColor`` / ``.curveColor[R/G/B]``, else None."""
    text = str(plug)
    if "." not in text:
        return None
    node, attr = text.rsplit("|", 1)[-1].split(".", 1)
    if attr not in ("useCurveColor", "ucc", "curveColor", "cc", "curveColorR", "curveColorG", "curveColorB") \
            or bpy.data.objects.get(node) is not None:
        return None
    from .cmds_anim import curve_name
    from .cmds_key_ops2 import scene_curves
    for ob, key, fc in scene_curves():
        if curve_name(ob, key) == node:
            return fc, attr
    return None


def getAttr(*args, **kwargs):
    """``getAttr``; also the data nodes and the animCurve colour attributes."""
    if len(args) == 1 and not kwargs:
        found = _data_plug(args[0])
        if found is not None:
            v = found[1][found[2]]
            return [tuple(v)] if isinstance(v, (list, tuple)) or hasattr(v, "to_list") else v
        cv = _curve_plug(args[0])
        if cv is not None:
            fc, attr = cv
            if attr in ("useCurveColor", "ucc"):
                return fc.color_mode == 'CUSTOM'
            col = tuple(float(c) for c in fc.color)
            return [col] if attr in ("curveColor", "cc") else col["RGB".index(attr[-1])]
        node, _dot, attr = str(args[0]).rpartition(".")
        if attr in ("nodeState", "nds"):
            try:
                return _BASE["getAttr"](*args, **kwargs)
            except (ValueError, RuntimeError):
                if _known_node(node):
                    return 0        # Maya's Normal: the kit has no frozen / blocked nodes
                raise
    return _BASE["getAttr"](*args, **kwargs)


def _known_node(node):
    from ..operators import anim_snapshot
    short = node.rsplit("|", 1)[-1]
    if _node(short) is not None or any(str(o.get(anim_snapshot.NODE, "")) == short for o in bpy.data.objects):
        return True
    try:
        return bool(_BASE["objExists"](short))
    except (ValueError, RuntimeError, TypeError):
        return False


def setAttr(*args, **kwargs):
    """``setAttr``; also the data nodes and the animCurve colour attributes."""
    if len(args) >= 2 and not {k for k in kwargs if k not in ("type", "typ")}:
        found = _data_plug(args[0])
        if found is not None:
            node, rec, attr = found
            vals = list(_flatten(args[1:]))
            default = _TYPES[rec["type"]][attr]
            if isinstance(default, list):
                if len(vals) != len(default):
                    raise RuntimeError(f"setAttr: {args[0]} takes {len(default)} values")
                rec[attr] = [float(v) for v in vals]
            elif len(vals) != 1:
                raise RuntimeError(f"setAttr: {args[0]} takes one value")
            elif isinstance(default, str):
                rec[attr] = str(vals[0])
            elif isinstance(default, bool):
                rec[attr] = bool(vals[0])
            elif isinstance(default, int):
                rec[attr] = int(vals[0])
            else:
                rec[attr] = float(vals[0])
            _store(node, rec)
            return None
        cv = _curve_plug(args[0])
        if cv is not None:
            fc, attr = cv
            vals = [float(v) for v in _flatten(args[1:])]
            if attr in ("useCurveColor", "ucc"):
                fc.color_mode = 'CUSTOM' if vals and vals[0] else 'AUTO_RGB'
            elif attr in ("curveColor", "cc"):
                if len(vals) != 3:
                    raise RuntimeError(f"setAttr: {args[0]} takes three values")
                fc.color = vals
            else:
                col = list(fc.color)
                col["RGB".index(attr[-1])] = vals[0]
                fc.color = col
            return None
    return _BASE["setAttr"](*args, **kwargs)


def ls(*args, **kwargs):
    """``ls``; also ``-type timeSliderBookmark / audio`` (the data nodes, then the kit's sound strips)."""
    typ = kwargs.get("type", kwargs.get("typ"))
    if isinstance(typ, str) and typ in _TYPES and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        mine = [n for n, rec in _nodes().items() if rec.get("type") == typ]
        return mine + (list(_BASE["ls"](*args, **kwargs) or []) if typ == "audio" else [])
    return _BASE["ls"](*args, **kwargs)


def nodeType(*args, **kwargs):
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        rec = _node(str(names[0]).split(".")[0])
        if rec is not None:
            return rec["type"]
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    if not kwargs and _node(str(name).split(".")[0]) is not None:
        return True
    return _BASE["objExists"](name, **kwargs)


def delete(*args, **kwargs):
    """``delete``; also the data nodes."""
    names = [str(n) for n in _flatten(args)]
    mine = [n for n in names if _node(n) is not None]
    if mine and not kwargs:
        for n in mine:
            rec = _node(n)
            del _nodes()[n.rsplit("|", 1)[-1]]
            if rec.get("type") == "timeSliderBookmark":
                _sync_marker(n.rsplit("|", 1)[-1], None)
        rest = [n for n in names if n not in mine]
        return _BASE["delete"](rest) if rest else None
    return _BASE["delete"](*args, **kwargs)


def DeleteAllSounds(*args, **kwargs):
    """Edit > Delete All by Type > Sounds."""
    _runtime("DeleteAllSounds", args, kwargs)
    doomed = ls(type="audio")
    if doomed:
        delete(doomed)
    return None


# --- time slider bookmarks ---------------------------------------------------------------------------------------

def _now():
    return float(bpy.context.scene.frame_current)


def _go(frame):
    _shim.currentTime(frame)


def _frame(bm):
    """Playback range = the bookmark's; the current time comes inside it."""
    _name, start, stop = bm
    _shim.playbackOptions(minTime=start, maxTime=stop)
    t = _now()
    if t < start or t > stop:
        _go(start)


def _next(after=True):
    t = _now()
    marks = bookmarks()
    if after:
        return next((b for b in marks if b[1] > t + 1e-6), None)
    return next((b for b in reversed(marks) if b[1] < t - 1e-6), None)


def NextTimeSliderBookmark(*args, **kwargs):
    """Visualize > Time Slider Bookmarks > Next Bookmark: the current time goes to the next bookmark's start."""
    _runtime("NextTimeSliderBookmark", args, kwargs)
    bm = _next(True)
    if bm is not None:
        _go(bm[1])
    return None


def PreviousTimeSliderBookmark(*args, **kwargs):
    """... > Previous Bookmark: to the start of the last bookmark starting before the current time."""
    _runtime("PreviousTimeSliderBookmark", args, kwargs)
    bm = _next(False)
    if bm is not None:
        _go(bm[1])
    return None


def FrameTimeSliderBookmark(*args, **kwargs):
    """... > Frame Bookmark: the playback range becomes the selected bookmarks' (their nodes selected); none
    selected: nothing changes (GUI Maya 2027, parity 2037)."""
    _runtime("FrameTimeSliderBookmark", args, kwargs)
    from .cmds_nodes import extra_selection
    picked = set(extra_selection())
    sel = [b for b in bookmarks() if b[0] in picked]
    if sel:
        _frame((sel[0][0], min(b[1] for b in sel), max(b[2] for b in sel)))
    return None


def FrameNextTimeSliderBookmark(*args, **kwargs):
    """... > Frame Next Bookmark."""
    _runtime("FrameNextTimeSliderBookmark", args, kwargs)
    bm = _next(True)
    if bm is not None:
        _frame(bm)
    return None


def FramePreviousTimeSliderBookmark(*args, **kwargs):
    """... > Frame Previous Bookmark."""
    _runtime("FramePreviousTimeSliderBookmark", args, kwargs)
    bm = _next(False)
    if bm is not None:
        _frame(bm)
    return None


def QuickCreateTimeSliderBookmark(*args, **kwargs):
    """... > Create without its window: a bookmark over the selected Time Slider range, else at the current frame
    (operators/bookmarks.current_range; GUI Maya 2027, parity 2040)."""
    _runtime("QuickCreateTimeSliderBookmark", args, kwargs)
    from ..operators import bookmarks as kit_bookmarks
    start, stop = kit_bookmarks.current_range(bpy.context)
    node = createNode("timeSliderBookmark", name="timeSliderBookmark1")
    rec = _node(node)
    rec.update(name=node, timeRangeStart=float(start), timeRangeStop=float(stop))
    _store(node, rec)
    return node


# --- File: workspace, open, grid -----------------------------------------------------------------------------------

_WS = {"root": "", "rules": {}}


def _default_root():
    """The kit's current project (operators/project: Set Project, else the kit's default project); never the
    user's own Maya folder (~/maya/projects/default), which GUI Maya writes."""
    from ..operators import project as kit_project
    return kit_project.current_root().replace("\\", "/").rstrip("/") + "/"


def _ws_root():
    return _WS["root"] or _default_root()


def _ws_file(root):
    return os.path.join(root, "workspace.mel")


def _read_rules(root):
    rules = {}
    path = _ws_file(root)
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                parts = line.replace(";", " ").split('"')
                if line.strip().startswith("workspace") and ("-fr" in line or "-fileRule" in line) and len(parts) >= 5:
                    rules[parts[1]] = parts[3]
    return rules


def _write_rules(root, rules):
    os.makedirs(root, exist_ok=True)
    with open(_ws_file(root), "w", encoding="utf-8") as fh:
        fh.write("//Maya 2027 Project Definition\n\n")
        for k in sorted(rules):
            fh.write(f'workspace -fr "{k}" "{rules[k]}";\n')


def workspace(*args, **kwargs):
    """``workspace`` = File > Set Project / Project Window: -newWorkspace / -openWorkspace <dir>, -saveWorkspace,
    -fileRule [rule, folder], -query -rootDirectory / -fileRule / -fileRuleEntry rule."""
    f = _Flags("workspace", kwargs)
    query = f.get("query", "q", False)
    new = f.get("newWorkspace", "n", False)
    open_ = f.get("openWorkspace", "o", False)
    save = f.get("saveWorkspace", "s", False)
    rd = f.get("rootDirectory", "rd", False)
    rule = f.get("fileRule", "fr")
    entry = f.get("fileRuleEntry", "fre")
    f.get("update", "u", False)
    f.done()
    names = [str(a) for a in _flatten(args)]
    if query:
        if rd:
            return _ws_root()
        if rule is not None:
            out = []
            for k in sorted(_WS["rules"]):
                out += [k, _WS["rules"][k]]
            return out
        raise TypeError("workspace -query needs -rootDirectory or -fileRule")
    if entry is not None:
        return _WS["rules"].get(str(entry), "")
    if new or open_:
        if not names:
            raise RuntimeError("workspace: name the project folder")
        root = os.path.abspath(os.path.expanduser(names[0])).replace("\\", "/").rstrip("/") + "/"
        if open_ and not os.path.isdir(root):
            raise RuntimeError(f"workspace: no such folder {root}")
        _WS["root"] = root
        _WS["rules"] = {} if new else _read_rules(root)
        if new:
            _write_rules(root, _WS["rules"])
        return None
    if save:
        _write_rules(_ws_root(), _WS["rules"])
        return None
    if rule is not None:
        vals = [str(v) for v in _flatten([rule])]
        if len(vals) != 2:
            raise RuntimeError("workspace -fileRule takes a rule and a folder")
        _WS["rules"][vals[0]] = vals[1]
        return None
    raise TypeError("workspace: use -newWorkspace, -openWorkspace, -saveWorkspace, -fileRule or -query")


_SAVED = {"print": None}       # the scene's fingerprint when it was last saved / opened / made new


def _fingerprint():
    """What a script change shows in: each object's name, transform and point count (Blender only marks the file
    dirty for operator changes, a ``cmds.move`` from a script doesn't)."""
    out = []
    for ob in bpy.context.scene.objects:
        m = tuple(round(v, 6) for row in ob.matrix_basis for v in row)
        n = len(ob.data.vertices) if ob.type == 'MESH' else 0
        out.append((ob.name, m, n))
    return tuple(sorted(out))


def file(*args, **kwargs):  # noqa: A001 - Maya's command name
    """``file``; -open leaves nothing selected (Maya doesn't keep the saved selection); -query -modified also sees
    changes a script made since the last save."""
    query = kwargs.get("query") or kwargs.get("q")
    if query and (kwargs.get("modified") or kwargs.get("mf")):
        if _BASE["file"](*args, **kwargs):
            return True
        return _SAVED["print"] is not None and _SAVED["print"] != _fingerprint()
    out = _BASE["file"](*args, **kwargs)
    if query:
        return out
    if kwargs.get("open") or kwargs.get("o"):
        _shim.select(clear=True)
    if any(kwargs.get(k) for k in ("open", "o", "save", "s", "new")):
        _SAVED["print"] = _fingerprint()
    return out


_GRID = {"toggle": True, "size": 12.0, "spacing": 5.0, "divisions": 5}


def _grid():
    rec = dict(_GRID)
    rec.update(bpy.context.scene.get(GRID_PROP, {}))
    return rec


def grid(*args, **kwargs):
    """``grid -toggle 0 / 1`` = Display > Grid (the 3D Views' floor grid); -size / -spacing / -divisions are kept;
    -reset brings Maya's defaults back."""
    f = _Flags("grid", kwargs)
    query = f.get("query", "q", False)
    vals = {"toggle": f.get("toggle", "tgl"), "size": f.get("size", "s"), "spacing": f.get("spacing", "sp"),
            "divisions": f.get("divisions", "d")}
    reset = f.get("reset", "r", False)
    f.done()
    if list(_flatten(args)):
        raise TypeError("grid takes no arguments")
    rec = _grid()
    if query:
        for k, v in vals.items():
            if v is not None:
                return bool(rec[k]) if k == "toggle" else rec[k]
        raise TypeError("grid -query needs a flag")
    if reset:
        rec = dict(_GRID)
    for k, v in vals.items():
        if v is not None:
            rec[k] = bool(v) if k == "toggle" else int(v) if k == "divisions" else float(v)
    bpy.context.scene[GRID_PROP] = rec
    wm = bpy.context.window_manager
    for win in (wm.windows if wm is not None else ()):
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                for space in area.spaces:
                    if space.type == 'VIEW_3D':
                        space.overlay.show_floor = rec["toggle"]
    return None


# --- Edit / Modify ------------------------------------------------------------------------------------------------

def TransferAttributeValues(*args, **kwargs):
    """Edit > Transfer Attribute Values: the first selected object's keyable values onto the other selected ones
    (the attributes they have, unlocked and not driven)."""
    _runtime("TransferAttributeValues", args, kwargs)
    sel = [o.name for o in _shim._selection()]
    if len(sel) < 2:
        raise RuntimeError("Transfer Attribute Values: select the source, then the targets")
    src, dsts = sel[0], sel[1:]
    attrs = _shim.listAttr(src, keyable=True) or []
    for dst in dsts:
        have = set(_shim.listAttr(dst, keyable=True) or [])
        for a in attrs:
            if a not in have or _shim.getAttr(f"{dst}.{a}", lock=True):
                continue
            if _shim.listConnections(f"{dst}.{a}", source=True, destination=False):
                continue
            _shim.setAttr(f"{dst}.{a}", _shim.getAttr(f"{src}.{a}"))
    return None


def _set_eval(kind, on):
    ev = bpy.context.scene.allset_eval
    if getattr(ev, kind) != on:
        setattr(ev, kind, on)


def _eval_command(cmd, kind, on):
    def command(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        _set_eval(kind, on)
        return None
    command.__name__ = cmd
    command.__doc__ = f"Modify > Evaluate Nodes > {kind} {'on' if on else 'off'}."
    return command


DisableParticles = _eval_command("DisableParticles", "particle", False)
EnableParticles = _eval_command("EnableParticles", "particle", True)
DisableRigidBodies = _eval_command("DisableRigidBodies", "rigidbody", False)
EnableRigidBodies = _eval_command("EnableRigidBodies", "rigidbody", True)
DisableSnapshots = _eval_command("DisableSnapshots", "snapshot", False)
EnableSnapshots = _eval_command("EnableSnapshots", "snapshot", True)
DisableFluids = _eval_command("DisableFluids", "fluid", False)
EnableFluids = _eval_command("EnableFluids", "fluid", True)


def snapshot(*args, **kwargs):
    """``snapshot``; -name n names the group ``nGroup`` and the snapshot node ``n`` (one geometry object)."""
    name = kwargs.get("name", kwargs.get("n"))
    out = _BASE["snapshot"](*args, **kwargs)
    if name and out and len(out) == 2:
        from ..operators import anim_snapshot
        grp = bpy.data.objects.get(out[0])
        if grp is not None:
            from ..operators import prim_history
            old = str(grp.get(anim_snapshot.NODE, ""))
            grp.name = str(name) + "Group"
            grp[anim_snapshot.NODE] = str(name)
            for copy in grp.children:
                rec = copy.data.get(prim_history.KEY) if copy.data is not None else None
                if rec is None:
                    continue
                rec = rec.to_dict()
                if rec.get("name") == old:
                    rec["name"] = str(name)
                for entry in rec.get(prim_history.CHAIN, []):
                    if entry.get("name") == old:
                        entry["name"] = str(name)
                copy.data[prim_history.KEY] = rec
            out = [grp.name, str(name)]
    return out


def rigidBody(*args, **kwargs):
    """``rigidBody``; making one returns its name (a string, like Maya), not a list."""
    out = _BASE["rigidBody"](*args, **kwargs)
    return out[0] if isinstance(out, list) and len(out) == 1 and not (kwargs.get("q") or kwargs.get("query")) else out


def PositionAlongCurve(*args, **kwargs):
    """Modify > Snap Align Objects > Position Along Curve (defaults): the selected objects, the curve selected
    last, spread evenly by length from the curve's start to its end."""
    _runtime("PositionAlongCurve", args, kwargs)
    sel = [o for o in _shim._selection()]
    if len(sel) < 2 or sel[-1].type != 'CURVE':
        raise RuntimeError("Position Along Curve: select the objects, then the curve")
    crv, objs = sel[-1].name, sel[:-1]
    n = len(objs)
    for i, ob in enumerate(objs):
        u = i / (n - 1) if n > 1 else 0.0
        p = _shim.pointOnCurve(crv, parameter=u, turnOnPercentage=True, position=True)
        _shim.xform(ob.name, worldSpace=True, translation=list(p))
    _shim._select_only(sel)
    return None


# --- Deform ---------------------------------------------------------------------------------------------------------

def HideIntermediateObjects(*args, **kwargs):
    """Deform > Hide Intermediate Objects on the selection (operators/intermediate_objects.py)."""
    from ..operators import intermediate_objects
    _runtime("HideIntermediateObjects", args, kwargs)
    intermediate_objects.hide_intermediate(bpy.context)
    _shim._view_layer()
    return None


def _deformed(deformer):
    from .cmds_deform_ops import _modifier
    ob, md = _modifier(str(deformer))
    if md is None:
        raise RuntimeError(f"{deformer} is not a deformer")
    return ob


def _shape_object(name):
    return _shim._object(str(name))


def _local_points(ob):
    from ..operators import units
    k = units.maya_unit(bpy.context.scene)
    return [(v.co.x / k, v.co.z / k, -v.co.y / k) for v in ob.data.vertices]


def _weights(deformer, ob):
    return _shim.percent(deformer, f"{ob.name}.vtx[0:{len(ob.data.vertices) - 1}]", q=True, v=True)


def _closest(p, pts):
    return min(range(len(pts)), key=lambda i: sum((a - b) ** 2 for a, b in zip(p, pts[i])))


_MIRROR_AXIS = {"YZ": 0, "XZ": 1, "XY": 2}


def copyDeformerWeights(*args, **kwargs):
    """``copyDeformerWeights -ss shape -ds shape -sd deformer -dd deformer`` = Deform > Mirror Deformer Weights
    (-mirrorMode YZ / XZ / XY: the positive side onto the negative one, -mirrorInverse the other way; points on
    the plane keep their weight) or Deform > Copy Deformer Weights (-noMirror: each point takes the weight of the
    source shape's closest point). Points are compared in object space."""
    f = _Flags("copyDeformerWeights", kwargs)
    ss = f.get("sourceShape", "ss")
    ds = f.get("destinationShape", "ds")
    sd = f.get("sourceDeformer", "sd")
    dd = f.get("destinationDeformer", "dd")
    mode = f.get("mirrorMode", "mm")
    inverse = f.get("mirrorInverse", "mi", False)
    no_mirror = f.get("noMirror", "nm", False)
    assoc = f.get("surfaceAssociation", "sa", "closestPoint")
    f.get("uvSpace", "uv")
    f.done()
    if sd is None:
        raise RuntimeError("copyDeformerWeights: -sourceDeformer is needed")
    dd = dd or sd
    if str(assoc) != "closestPoint":
        raise RuntimeError(f"copyDeformerWeights: -surfaceAssociation {assoc} is not supported (closestPoint)")
    src = _shape_object(ss) if ss else _deformed(sd)
    dst = _shape_object(ds) if ds else (src if not no_mirror else _deformed(dd))
    if src is None or dst is None:
        raise RuntimeError("copyDeformerWeights: no such shape")
    sp, dp = _local_points(src), _local_points(dst)
    sw = _weights(sd, src)
    new = list(_weights(dd, dst))
    if no_mirror or mode is None:
        for i, p in enumerate(dp):
            new[i] = sw[_closest(p, sp)]
    else:
        axis = _MIRROR_AXIS.get(str(mode).upper())
        if axis is None:
            raise RuntimeError(f"copyDeformerWeights: -mirrorMode {mode} must be YZ, XZ or XY")
        sign = -1.0 if inverse else 1.0
        tol = 1e-4
        side = [i for i, p in enumerate(sp) if p[axis] * sign > tol]
        if side:
            for i, p in enumerate(dp):
                if p[axis] * sign < -tol:
                    m = list(p)
                    m[axis] = -m[axis]
                    j = min(side, key=lambda s, m=m: sum((a - b) ** 2 for a, b in zip(m, sp[s])))
                    new[i] = sw[j]
    for i, w in enumerate(new):
        _shim.percent(dd, f"{dst.name}.vtx[{i}]", v=w)
    return None


def _shape_name(ob):
    shapes = _shim.listRelatives(ob.name, shapes=True) or []
    return shapes[0] if shapes else ob.name


def deformerWeights(*args, **kwargs):
    """``deformerWeights file.xml -export / -im -deformer d [-path dir]`` = Deform > Export / Import Weights: the
    deformer's per-point weights in Maya's XML layout; import matches points by index."""
    f = _Flags("deformerWeights", kwargs)
    export = f.get("export", "ex", False)
    im = f.get("im", "im", False)
    deformer = f.get("deformer", "df")
    path = f.get("path", "p")
    method = f.get("method", "m", "index")
    f.get("shape", "sh")
    f.get("format", "fm", "XML")
    f.get("defaultValue", "dv")
    f.done()
    names = [str(a) for a in _flatten(args)]
    if len(names) != 1 or deformer is None or export == im:
        raise RuntimeError("deformerWeights: give one file, -deformer and -export or -im")
    if str(method) != "index":
        raise RuntimeError(f"deformerWeights: -method {method} is not supported (index)")
    full = os.path.join(str(path), names[0]) if path else names[0]
    deformers = [str(d) for d in _flatten([deformer])]
    if export:
        root = ET.Element("deformerWeight")
        ET.SubElement(root, "headerInfo", fileName=full.replace("\\", "/"),
                      worldMatrix="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1")
        done = set()
        for d in deformers:
            ob = _deformed(d)
            shape = _shape_name(ob)
            if shape not in done:
                done.add(shape)
                pts = _local_points(ob)
                el = ET.SubElement(root, "shape", name=shape, group="0", stride="3", size=str(len(pts)),
                                   max=str(len(pts)))
                for i, p in enumerate(pts):
                    ET.SubElement(el, "point", index=str(i), value=" ".join("%.3f" % c for c in p))
            ws = _weights(d, ob)
            el = ET.SubElement(root, "weights", deformer=d, source=shape, shape=shape, layer="0",
                               defaultValue="1.000", size=str(len(ws)), max=str(len(ws) - 1))
            for i, w in enumerate(ws):
                ET.SubElement(el, "point", index=str(i), value="%.3f" % w)
        os.makedirs(os.path.dirname(os.path.abspath(full)), exist_ok=True)
        ET.ElementTree(root).write(full, encoding="utf-8", xml_declaration=True)
        return full
    if not os.path.isfile(full):
        raise RuntimeError(f"deformerWeights: no such file {full}")
    root = ET.parse(full).getroot()
    for d in deformers:
        ob = _deformed(d)
        els = [e for e in root.findall("weights") if e.get("deformer") == d] or root.findall("weights")[:1]
        if not els:
            raise RuntimeError(f"deformerWeights: {full} has no weights for {d}")
        n = len(ob.data.vertices)
        vals = [float(els[0].get("defaultValue", 1.0))] * n
        for p in els[0].findall("point"):
            i = int(p.get("index"))
            if 0 <= i < n:
                vals[i] = float(p.get("value"))
        for i, w in enumerate(vals):
            _shim.percent(d, f"{ob.name}.vtx[{i}]", v=w)
    return None


# Maya nonLinear flag -> deformer attribute (the same name)
_NL_EDIT = (("curvature", "cur"), ("lowBound", "lb"), ("highBound", "hb"), ("startAngle", "sa"), ("endAngle", "ea"),
            ("factor", "f"), ("expand", "exp"), ("startSmoothness", "ss"), ("endSmoothness", "es"),
            ("startFlareX", "sfx"), ("startFlareZ", "sfz"), ("endFlareX", "efx"), ("endFlareZ", "efz"),
            ("curve", "c"), ("amplitude", "amp"), ("wavelength", "wav"), ("offset", "off"), ("dropoff", "dr"),
            ("minRadius", "mnr"), ("maxRadius", "mxr"))


def nonLinear(*args, **kwargs):
    """``nonLinear``; ``-edit`` sets the named deformer's attributes (``nonLinear sine1 -e -amplitude 0.5``)."""
    if not (kwargs.get("edit") or kwargs.get("e")):
        return _BASE["nonLinear"](*args, **kwargs)
    f = _Flags("nonLinear", kwargs)
    f.get("edit", "e", False)
    values = {}
    for long, short in _NL_EDIT:
        v = f.get(long, short)
        if v is not None:
            values[long] = float(v)
    f.done()
    names = [str(n) for n in _flatten(args)]
    if not names:
        raise RuntimeError("nonLinear -edit: name the deformer")
    for n in names:
        for attr, v in values.items():
            _shim.setAttr(f"{n}.{attr}", v)
    return None


def blendShape(*args, **kwargs):
    """``blendShape bs -e -resetTargetDelta geometryIndex targetIndex``: Shape Editor > Shapes > Reset (the
    target's points back to the base's). Everything else goes on to the blendShape registered before."""
    rtd = kwargs.get("resetTargetDelta", kwargs.get("rtd"))
    if rtd is None:
        return _BASE["blendShape"](*args, **kwargs)
    from .cmds_deform_ops import _shape_key, _targets_of
    f = _Flags("blendShape", kwargs)
    edit = f.get("edit", "e", False)
    f.get("resetTargetDelta", "rtd")
    f.done()
    names = list(_flatten(args))
    if not edit or not names:
        raise RuntimeError("blendShape: -resetTargetDelta needs -edit and the blendShape node")
    items = [rtd] if not isinstance(rtd[0], (list, tuple)) else list(rtd)
    base, key = _shape_key(names[0])
    blocks = _targets_of(key)
    for item in items:
        index = int(item[1])
        if not 0 <= index < len(blocks):
            raise RuntimeError(f"blendShape: {names[0]} has no target {index}")
        block = blocks[index]
        ref = block.relative_key or key.reference_key
        for p, r in zip(block.data, ref.data):
            p.co = r.co
    base.data.update()
    _shim._view_layer()
    return None


# --- Mesh / UV / Skeleton -------------------------------------------------------------------------------------------

def polyCrease(*args, **kwargs):
    """``polyCrease``; -query gives -1 for edges / vertices without a crease (Maya's "no crease")."""
    out = _BASE["polyCrease"](*args, **kwargs)
    if (kwargs.get("query") or kwargs.get("q")) and isinstance(out, list):
        return [-1.0 if abs(float(v)) < 1e-9 else v for v in out]
    return out


def polyNormalizeUV(*args, **kwargs):
    """``polyNormalizeUV``; UV components normalize the faces holding them."""
    items = [str(a) for a in _flatten(args)]
    if any(".map[" in a for a in items):
        faces = []
        for a in items:
            if ".map[" in a:
                faces += _shim.polyListComponentConversion(a, fromUV=True, toFace=True) or []
            else:
                faces.append(a)
        args = (faces,)
    return _BASE["polyNormalizeUV"](*args, **kwargs)


def _world(name):
    return _shim.xform(name, q=True, worldSpace=True, translation=True)


def joint(*args, **kwargs):
    """``joint``; ``-edit -position x y z`` moves the joint to that world position (its children with it; with
    ``-component`` they keep their world positions)."""
    kwargs = dict(kwargs)
    comp = kwargs.pop("component", kwargs.pop("co", False))
    edit = kwargs.get("edit") or kwargs.get("e")
    pos = kwargs.get("position", kwargs.get("p"))
    if not edit or pos is None:
        if comp:
            raise RuntimeError("joint: -component goes with -edit -position on a joint")
        return _BASE["joint"](*args, **kwargs)
    if kwargs.get("relative") or kwargs.get("r"):
        raise RuntimeError("joint: -edit -position -relative is not supported in Maya Workflow Kit")
    kwargs.pop("position", None)
    kwargs.pop("p", None)
    kwargs.pop("absolute", None)
    kwargs.pop("a", None)
    names = [str(n) for n in _flatten(args)]
    if not names:
        sel = _shim.ls(selection=True, type="joint") or []
        names = sel[-1:]
    if not names:
        raise RuntimeError("joint: no joint given")
    out = _BASE["joint"](*args, **kwargs) if set(kwargs) - {"edit", "e"} else None
    p = [float(x) for x in _flatten([pos])]
    kids = [(c, _world(c)) for c in (_shim.listRelatives(names[0], children=True, type="joint") or [])] if comp else []
    _shim.move(p[0], p[1], p[2], names[0], absolute=True, worldSpace=True)
    for c, w in kids:
        _shim.move(w[0], w[1], w[2], c, absolute=True, worldSpace=True)
    return out


# --- Alembic ----------------------------------------------------------------------------------------------------------

def AbcExport(*args, **kwargs):
    """``AbcExport``; ``-sl`` without ``-root`` writes the selected objects (each one as a root)."""
    job = kwargs.get("jobArg", kwargs.get("j"))
    if isinstance(job, str):
        from .cmds_cache_ops import _job_tokens
        tokens = _job_tokens(job)
        if ("-sl" in tokens or "-selection" in tokens) and "-root" not in tokens and "-rt" not in tokens:
            sel = list(_shim._selection())
            picked = {o for o in sel}
            roots = [o for o in sel if not any(p in picked for p in _parents(o))]
            if not roots:
                raise RuntimeError("AbcExport: -sl with nothing selected")
            rest = [t for t in tokens if t not in ("-sl", "-selection")]
            for r in roots:
                rest += ["-root", r.name]
            kwargs = dict(kwargs)
            kwargs.pop("j", None)
            kwargs["jobArg"] = " ".join(_quote(t) for t in rest)
    return _BASE["AbcExport"](*args, **kwargs)


def _quote(t):
    return '"%s"' % t if " " in t else t


def _parents(ob):
    p = ob.parent
    while p is not None:
        yield p
        p = p.parent


def AbcImport(*args, **kwargs):
    """``AbcImport``; ``-mode open`` = a new scene, then the import; the selection stays (Maya's import keeps it)."""
    mode = kwargs.get("mode", kwargs.get("m", "import"))
    if mode == "open":
        kwargs = {k: v for k, v in kwargs.items() if k not in ("mode", "m")}
        _shim.file(new=True, force=True)
        return _BASE["AbcImport"](*args, **kwargs)
    keep = [o.name for o in _shim._selection()]
    out = _BASE["AbcImport"](*args, **kwargs)
    keep = [n for n in keep if bpy.data.objects.get(n) is not None]
    if keep:
        _shim.select(keep, replace=True)
    return out

