# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: Trax clip scheduling attributes and the clip ghost root (values from Maya 2027.3, measured in
mayapy; the clip evaluation itself is operators/trax_eval).

- ``clipSchedule <scheduler> -ci i`` with ``-weight`` / ``-hold`` / ``-preCycle`` / ``-postCycle`` / ``-scale`` /
  ``-sourceStart`` / ``-sourceEnd`` / ``-start`` / ``-weightStyle`` (flag names as Autodesk's clipSchedule reference;
  ``-cycle`` = the obsolete postCycle) edits clip i (postCycle = the NLA strip's
  repeat - 1, scale / source range / start = the strip's own; weight, hold and preCycle are kept per clip instance
  on the scene, ``trax_eval.ATTRS``); ``-allAbsolute`` / ``-allRelative`` / ``-defaultAbsolute`` /
  ``-rotationsAbsolute`` set the clip's channel offsets. ``-q -ci i -weight`` (etc.) reads them back, and the
  ``-q`` clip lines carry preCycle and hold like Maya's.
- Trax Editor > Edit > Set Clip Ghost Root (``performSetOffsetObject; performSetHierarchyRoot;``): the picked object
  becomes the current character's ghost root (GUI Maya: its translate / rotate channels join the character and the
  character's clips turn absolute, the answers of Maya's two dialogs, parity 2917), and a ``clipToGhostData`` node is made for the character
  (``clipToGhostData1``): its ``character`` plug takes ``<char>.message`` and its ``clipSourceStart[i]`` /
  ``clipSourceEnd[i]`` / ``clipPreCycle[i]`` / ``clipPostCycle[i]`` plugs the character's clip i (parity 2915).
  ``ls -type clipToGhostData``, ``nodeType``, ``objExists`` and ``listConnections`` (``-c`` / ``-p``) know it.
- After every top-level command the Trax result tracks are brought up to date (``trax_eval.after_command``).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _flatten

_WRAPPED = ["clipSchedule", "ls", "nodeType", "objExists", "listConnections"]
_PROCS = ["performSetOffsetObject", "performSetHierarchyRoot"]
__all__ = _WRAPPED + _PROCS
MEL_PROCS = tuple(_PROCS)

_BASE = {}
GHOST = "allset_trax_ghost_data"       # scene: {node: {"character": name, "clips": [instances]}}
ROOT = "allset_trax_ghost_root"        # scene: {character: ghost root object}
GHOST_TYPE = "clipToGhostData"
MSG_NO_CHARACTER = "Set a current character first."
MSG_PICK_ROOT = "Select the object to use as the clip ghost root."

# flag (long, short) -> Maya attribute name kept for the clip
_FLAGS = {"weight": "w", "hold": "ph", "preCycle": "prc", "postCycle": "poc", "scale": "sc", "sourceStart": "ss",
          "sourceEnd": "se", "weightStyle": "ws", "allAbsolute": "aa", "allRelative": "ar",
          "defaultAbsolute": "da", "rotationsAbsolute": "ra"}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it) and hook the Trax result refresh."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))
    from ..operators import trax_eval
    if trax_eval.after_command not in _shim.AFTER_COMMAND:
        _shim.AFTER_COMMAND.append(trax_eval.after_command)


def _tc():
    from ..operators import trax_clips
    return trax_clips


def _te():
    from ..operators import trax_eval
    return trax_eval


def _pop(kw, long, short):
    out = None
    for k in (long, short):
        if k in kw:
            out = kw.pop(k)
    return out


# --- clipSchedule ------------------------------------------------------------------------------------------------------

def _lines(sched):
    return [str(x) for x in (_BASE["clipSchedule"](sched, q=True) or [])]


def _name_at(sched, index):
    for line in _lines(sched):
        parts = line.strip().split(",")
        if len(parts) > 1 and parts[1] == str(int(index)):
            return parts[0]
    raise RuntimeError(f"clipSchedule: no clip at index {index}")


def _rows(name):
    return _tc().instances(bpy.context.scene, name)


def _query(name, what):
    scene = bpy.context.scene
    rows = _rows(name)
    st = rows[0][2] if rows else None
    a = _te().attrs(scene, name)
    if what == "weight":
        return float(a["weight"])
    if what == "hold":
        return float(a["hold"])
    if what == "preCycle":
        return float(a["pre"])
    if what == "postCycle":
        return max(st.repeat - 1.0, 0.0) if st else 0.0
    if what == "scale":
        return st.scale if st else 1.0
    if what == "sourceStart":
        return st.action_frame_start if st else 0.0
    if what == "sourceEnd":
        return st.action_frame_end if st else 0.0
    if what == "weightStyle":
        return int(a["weightStyle"])
    return a["offset"] == what


def _edit(name, vals):
    scene = bpy.context.scene
    te, tc = _te(), _tc()
    rows = _rows(name)
    for key in ("weight", "hold"):
        if key in vals:
            te.set_attr(scene, name, key, float(vals[key]))
    if "preCycle" in vals:
        te.set_attr(scene, name, "pre", max(float(vals["preCycle"]), 0.0))
    if "weightStyle" in vals:
        te.set_attr(scene, name, "weightStyle", int(vals["weightStyle"]))
    for key in ("allAbsolute", "allRelative", "defaultAbsolute", "rotationsAbsolute"):
        if vals.get(key):
            te.set_attr(scene, name, "offset", key)
    for ob, _tr, st in rows:
        if "sourceStart" in vals:
            st.action_frame_start = float(vals["sourceStart"])
        if "sourceEnd" in vals:
            st.action_frame_end = float(vals["sourceEnd"])
        if "scale" in vals and float(vals["scale"]) > 0:
            st.scale = float(vals["scale"])
        if "postCycle" in vals:
            st.repeat = 1.0 + max(float(vals["postCycle"]), 0.0)
        if "start" in vals:
            st.frame_start_ui = float(vals["start"])
        tc.settle(ob)


def _with_attrs(line):
    """A ``clipSchedule -q`` line with the clip's preCycle and hold (fields 7 and 9) filled in."""
    text = str(line)
    parts = text.strip().split(",")
    if len(parts) < 9:
        return line
    a = _te().attrs(bpy.context.scene, parts[0])
    parts[6] = f"{float(a['pre']):.6f}"
    parts[8] = f"{float(a['hold']):.6f}"
    return ",".join(parts) + ("\n" if text.endswith("\n") else "")


def clipSchedule(*args, **kwargs):
    """clipSchedule with Maya's clip weight / hold / cycle / scale / source range / offset flags (module notes)."""
    kw = dict(kwargs)
    query = bool(kw.get("query", kw.get("q", False)))
    mine = {}
    for long, short in _FLAGS.items():
        v = _pop(kw, long, short)
        if v is not None:
            mine[long] = v
    cycle = _pop(kw, "cycle", "c")          # obsolete in Maya's docs: postCycle
    if cycle is not None and "postCycle" not in mine:
        mine["postCycle"] = cycle
    ci = kw.get("clipIndex", kw.get("ci"))
    names = [str(n) for n in _flatten(args)]
    if query:
        if mine and ci is not None and names:
            return _query(_name_at(names[0], ci), next(iter(mine)))
        res = _BASE["clipSchedule"](*args, **kw)
        if isinstance(res, list) and ci is None and "instance" not in kw and "ins" not in kw:
            return [_with_attrs(r) for r in res]
        return res
    start = None
    if ci is not None and "instance" not in kw and "ins" not in kw:
        start = _pop(kw, "start", "s")
    if mine or start is not None:
        if ci is None or not names:
            raise RuntimeError("clipSchedule: name the clip scheduler and the clip index (-ci)")
        if start is not None:
            mine["start"] = start
        _edit(_name_at(names[0], ci), mine)
    rest = {k: v for k, v in kw.items() if k not in ("clipIndex", "ci", "edit", "e")}
    res = None
    if rest or not mine:
        if names and ci is not None:
            kw.pop("ci", None)
            kw["clipIndex"] = _base_index(names[0], ci)
        for key in ("blend", "b"):
            if names and kw.get(key) is not None:
                kw[key] = tuple(_base_index(names[0], i) for i in _flatten([kw[key]]))
        making = names and ("instance" in kw or "ins" in kw)
        before = set(_tc().instance_names(bpy.context.scene)) if making else set()
        res = _BASE["clipSchedule"](*args, **kw)
        if making:
            made = [n for n in _tc().instance_names(bpy.context.scene) if n not in before]
            if made:
                res = _created(made[0])
    bpy.context.view_layer.update()
    return res


def _base_order(sched):
    from . import cmds_r9def_b_ops as r9
    return r9._clips(r9._members(sched))


def _base_index(sched, index):
    """Maya's clip index (creation order, kept by cmds_cov18_ops) -> the index the base command uses (track order)."""
    order = _base_order(sched)
    name = _name_at(sched, index)
    return order.index(name) if name in order else int(index)


def _created(name):
    """A clip ``-instance`` just made takes the next Maya index (Maya numbers clips in creation order)."""
    from . import cmds_cov18_ops as c18
    c18._keep_indices(new=[name])
    return int(c18._index_map()[name])


# --- clip ghost root -----------------------------------------------------------------------------------------------------

def _ghosts():
    return {k: dict(v) for k, v in (bpy.context.scene.get(GHOST) or {}).items()}


def performSetOffsetObject(*args):
    """Trax Editor > Edit > Set Clip Ghost Root, first part: the picked object becomes the current character's ghost
    root (Maya's offset object for Match Clips)."""
    from ..operators import character_sets as cs
    scene = bpy.context.scene
    ks = cs.current(scene)
    if ks is None:
        raise RuntimeError(MSG_NO_CHARACTER)
    picked = list(bpy.context.selected_objects)
    if not picked:
        raise RuntimeError(MSG_PICK_ROOT)
    root = picked[0]
    roots = dict(scene.get(ROOT) or {})
    roots[ks.bl_label] = root.name
    scene[ROOT] = roots
    # GUI Maya (parity 2917, recorded through the real dialogs): the root's translate / rotate channels the
    # character lacks are added (the ghost channels, "Continue"), and the character's clips are converted to absolute
    # offsets ("Yes")
    cs.add_members(ks, [(root, path, i) for path in ("location", "rotation_euler") for i in range(3)])
    te = _te()
    for name in _clip_names_of(ks.bl_label):
        te.set_attr(scene, name, "offset", "allAbsolute")
    bpy.context.view_layer.update()
    return None


def _clip_names_of(char):
    sched = _shim.character(char, q=True, scheduler=True)
    return [line.strip().split(",")[0] for line in _lines(sched)] if sched else []


def performSetHierarchyRoot(*args):
    """Second part: the character's clipToGhostData node, wired to the character and its clips."""
    from ..operators import character_sets as cs
    from .cmds_nodes import unique_node_name
    scene = bpy.context.scene
    ks = cs.current(scene)
    if ks is None:
        raise RuntimeError(MSG_NO_CHARACTER)
    char = ks.bl_label
    sched = _shim.character(char, q=True, scheduler=True)
    clips = [line.strip().split(",")[0] for line in _lines(sched)] if sched else []
    data = _ghosts()
    node = next((n for n, rec in data.items() if rec.get("character") == char), None)
    if node is None:
        node = unique_node_name(GHOST_TYPE + "1")
    data[node] = {"character": char, "clips": clips}
    scene[GHOST] = data
    return None


def _ghost_connections(node, rec):
    """[(own plug, other plug)] of a clipToGhostData node."""
    out = [(f"{node}.character", f"{rec['character']}.message")]
    for i, clip in enumerate(rec.get("clips", ())):
        for mine, theirs in (("clipSourceStart", "sourceStart"), ("clipSourceEnd", "sourceEnd"),
                             ("clipPreCycle", "preCycle"), ("clipPostCycle", "postCycle")):
            out.append((f"{node}.{mine}[{i}]", f"{clip}.{theirs}"))
    return out


def listConnections(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    data = _ghosts()
    if len(names) == 1 and names[0].split(".")[0] in data:
        node = names[0].split(".")[0]
        plugs = bool(kwargs.get("plugs", kwargs.get("p", False)))
        pairs = bool(kwargs.get("connections", kwargs.get("c", False)))
        out = []
        for mine, theirs in _ghost_connections(node, data[node]):
            other = theirs if plugs else theirs.split(".")[0]
            if pairs:
                out += [mine, other]
            elif other not in out:
                out.append(other)
        return out
    return _BASE["listConnections"](*args, **kwargs)


def ls(*args, **kwargs):
    typ = kwargs.get("type", kwargs.get("typ"))
    types = [str(t) for t in _flatten([typ])] if typ is not None else []
    if GHOST_TYPE not in types:
        return _BASE["ls"](*args, **kwargs)
    nodes = sorted(_ghosts())
    names = [str(n) for n in _flatten(args)]
    if names:
        nodes = [n for n in nodes if n in names]
    others = [t for t in types if t != GHOST_TYPE]
    res = []
    if others:
        kw = dict(kwargs)
        kw.pop("typ", None)
        kw["type"] = others
        res = list(_BASE["ls"](*args, **kw) or [])
    return res + [n for n in nodes if n not in res]


def nodeType(*args, **kwargs):
    names = [str(n) for n in _flatten(args)]
    if len(names) == 1 and names[0].split(".")[0] in _ghosts():
        return GHOST_TYPE
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    if str(name).split(".")[0] in _ghosts():
        return True
    return _BASE["objExists"](name, **kwargs)
