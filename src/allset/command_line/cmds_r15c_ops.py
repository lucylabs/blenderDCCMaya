# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 15c (parity scenarios 2600-2761; values from Maya 2027.3, GUI goldens where
headless mayapy differs):

- Modify > Evaluate Nodes (``doEnableNodeItems true|false <type>``) of node types the Nucleus module doesn't keep:
  the nodes ``ls -type`` lists get nodeState Normal / Has No Effect; a type nothing matches (Maya's own menu passes
  ``globalstitch``, which no node type is) changes nothing (2605, 2606).
- Playback > Set Range to > Enabled Clips / Selected / Sound Length (PlaybackRangeEnabledClips / PlaybackRangeHighlight
  / PlaybackRangeSound): the playback range becomes the enabled Trax clips' range, the time slider highlight (none in
  a script: unchanged) or the sound's range.
- Mesh Display / UV Editor > Per Instance Sharing: Share Instances (the selected instances share one per-instance
  colour / UV set group), Select Shared Instances (the other members of the selected instance's group; none: nothing
  selected), Make Selected Instance Current (the current set stays as it is: the kit's instances share one mesh).
- Mesh Display > Prelight (PreflightPolygon): the kit's Prelight (a lighting bake into the current colour set, made
  when missing), polyColorPerVertex in the history like Maya's.
- Mesh > Transfer Vertex Order / Edit Mesh > Reorder Vertices: Maya's interactive tools; started from a script they wait
  for picks with nothing selected (Maya 2027.3 GUI: the mesh as it was, selection empty).
- UV / UV Editor > Checker Map toggle (TogglePolyUVsCreateShader): the UV Editor's checkered display; the scene's
  shading as it was (Maya 2027.3: the mesh stays in initialShadingGroup, no texture node).
- Stereo: ``createNode cameraSet`` (a data node), Make / Break Links (MakeStereoLinks / BreakStereoRigs:
  Maya 2027.3 GUI leaves no cameraSet connection on the rig).
- Visualize > Ghost / Unghost Selected / Unghost All (``ghosting -action ghost|unghost|unghostAll``): the kit's ghosts
  and the transform's ``.ghosting``; ``ghosting -q -allGhostedObjects`` fails as in Maya 2027.3.
- File > Increment and Save (IncrementAndSave): the scene saved under its own name (Maya's default: incremental save
  off).

Loaded by cmds_shim.py (``__all__`` are the commands it adds or wraps, ``_extend_shim`` keeps the wrapped ones as
registered before)."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_WRAPPED = ["doEnableNodeItems", "createNode", "ls", "getAttr", "select"]
_RUNTIME = ["PlaybackRangeEnabledClips", "PlaybackRangeHighlight", "PlaybackRangeSound",
            "ShareColorInstances", "SelectSharedColorInstances", "ShareUVInstances", "SelectSharedUVInstances",
            "MakeUVInstanceCurrent", "PreflightPolygon", "TransferVertexOrder", "ReorderVertex",
            "TogglePolyUVsCreateShader", "MakeStereoLinks", "BreakStereoRigs", "IncrementAndSave",
            "ShowAllPolyComponents", "UVSnapTogether", "MoveInfluence", "DeleteSkinLayers", "HideMarkers",
            "ShowMarkers", "CreateConstraintClip", "CreateExpressionClip"]
_PROCS = ["texStackShells", "texSnapStackShells"]
__all__ = _WRAPPED + _RUNTIME + _PROCS + ["ghosting", "setKeyPath", "convertSolidTx"]
MEL_PROCS = tuple(_PROCS)

_BASE = {}
PATH_KEY_PROP = "allset_r15c_path_key"         # object: [frame, x, y, z] of a first Set Motion Path Key (Maya cm)
SHARE_PROP = "allset_r15c_instance_sharing"   # scene: {"color" | "uv": [[instance transform names], ...]}
CAMERA_SETS = ("cameraSet",)


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in _WRAPPED:
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def _sel_names():
    return [str(n) for n in (_shim.ls(selection=True) or [])]


# --- Modify > Evaluate Nodes --------------------------------------------------------------------------------------------

def doEnableNodeItems(state, node_type, *args, **kwargs):
    """``doEnableNodeItems true|false <type>``; node types the Nucleus module doesn't keep: nodeState of the nodes
    ``ls -type`` lists (none: nothing changes, as Maya's menu does for ``globalstitch``)."""
    from . import cmds_r14a_ops
    if str(node_type).strip() in cmds_r14a_ops.DEFAULTS:
        return _BASE["doEnableNodeItems"](state, node_type, *args, **kwargs)
    _Flags("doEnableNodeItems", kwargs).done()
    if args:
        raise TypeError("doEnableNodeItems: state and node type only")
    on = str(state).strip().lower() in ("true", "1", "on", "yes")
    from . import cmds_dyn_ops as dynops
    kind = str(node_type).strip()
    if kind == "nucleus":
        for ob in dynops._by_node("nucleus"):
            dynops._set_attrs(ob, {"nodeState": 0 if on else 1})
        return None
    try:
        nodes = _shim.ls(type=kind) or []
    except (ValueError, RuntimeError, TypeError):
        nodes = []
    for n in nodes:
        try:
            _shim.setAttr(f"{n}.nodeState", 0 if on else 1)
        except (ValueError, RuntimeError, TypeError, AttributeError):
            pass
    return None


_NUCLEUS_DEFAULTS = {"enable": True, "nodeState": 0}


def getAttr(*args, **kwargs):
    """``getAttr``; also a nucleus node's ``enable`` / ``nodeState`` (Maya's defaults until set)."""
    if len(args) == 1 and isinstance(args[0], str) and "." in args[0] and not kwargs:
        node, plug = args[0].split(".", 1)
        if plug in _NUCLEUS_DEFAULTS:
            from . import cmds_dyn_ops as dynops
            ob = bpy.data.objects.get(node.rsplit("|", 1)[-1])
            if ob is not None and dynops._node_type(ob) == "nucleus":
                return dynops._attrs(ob).get(plug, _NUCLEUS_DEFAULTS[plug])
    return _BASE["getAttr"](*args, **kwargs)


# --- Playback > Set Range to ----------------------------------------------------------------------------------------

def _set_range(lo, hi):
    if lo is None or hi is None:
        return
    _shim.playbackOptions(minTime=lo, maxTime=hi)


def PlaybackRangeEnabledClips(*args, **kwargs):
    """Playback > Set Range to > Enabled Clips: the playback range spans the enabled (unmuted) Trax clips."""
    _runtime("PlaybackRangeEnabledClips", args, kwargs)
    from ..operators import trax_clips
    scene = bpy.context.scene
    lo = hi = None
    for name in trax_clips.instance_names(scene):
        for _ob, _track, strip in trax_clips.instances(scene, name):
            if strip.mute:
                continue
            lo = strip.frame_start if lo is None else min(lo, strip.frame_start)
            hi = strip.frame_end if hi is None else max(hi, strip.frame_end)
    _set_range(lo, hi)
    return None


def PlaybackRangeHighlight(*args, **kwargs):
    """Playback > Set Range to > Selected: the range highlighted in the Time Slider (none from a script: the range
    stays)."""
    _runtime("PlaybackRangeHighlight", args, kwargs)
    return None


def PlaybackRangeSound(*args, **kwargs):
    """Playback > Set Range to > Sound Length: the playback range spans the scene's sound (its offset to its end)."""
    _runtime("PlaybackRangeSound", args, kwargs)
    from . import cmds_audio_ops as audio
    nodes = audio.audio_nodes()
    if nodes:
        s = nodes[0]
        _set_range(float(s.frame_final_start), float(s.frame_final_end) - 1.0)
    return None


# --- Per Instance Sharing -------------------------------------------------------------------------------------------

def _instances(ob):
    """Every transform sharing the mesh of ``ob`` (the kit's instances share one mesh datablock)."""
    if ob is None or ob.type != 'MESH':
        return []
    return [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.data == ob.data]


def _groups(kind):
    data = bpy.context.scene.get(SHARE_PROP)
    groups = (data.to_dict() if hasattr(data, "to_dict") else dict(data or {})).get(kind, [])
    return [list(g) for g in groups]


def _store(kind, groups):
    scene = bpy.context.scene
    data = scene.get(SHARE_PROP)
    data = data.to_dict() if hasattr(data, "to_dict") else dict(data or {})
    data[kind] = [list(g) for g in groups if len(g) > 0]
    scene[SHARE_PROP] = data


def _share(cmd, kind):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        picked = [o for o in _shim._selection() if o.type == 'MESH']
        if not picked:
            raise RuntimeError(f"{cmd}: select instances of one mesh")
        names = [o.name for o in picked]
        groups = [[n for n in g if n not in names] for g in _groups(kind)]
        groups.append(names)
        _store(kind, groups)
        return None
    fn.__name__ = cmd
    fn.__doc__ = (f"Per Instance Sharing > Share Instances ({'colour' if kind == 'color' else 'UV'}): the selected "
                  "instances share one per-instance set group; the selection stays.")
    return fn


def _select_shared(cmd, kind):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        picked = [o for o in _shim._selection() if o.type == 'MESH']
        names = {o.name for o in picked}
        others = []
        for g in _groups(kind):
            if names & set(g):
                others += [n for n in g if n not in names and n not in others]
        others = [n for n in others if bpy.data.objects.get(n) is not None]
        _shim.select(clear=True)
        if others:
            _shim.select(others)
        return None
    fn.__name__ = cmd
    fn.__doc__ = (f"Per Instance Sharing > Select Shared Instances ({'colour' if kind == 'color' else 'UV'}): the "
                  "other instances of the selected one's sharing group (none shared: nothing selected).")
    return fn


ShareColorInstances = _share("ShareColorInstances", "color")
ShareUVInstances = _share("ShareUVInstances", "uv")
SelectSharedColorInstances = _select_shared("SelectSharedColorInstances", "color")
SelectSharedUVInstances = _select_shared("SelectSharedUVInstances", "uv")


def MakeUVInstanceCurrent(*args, **kwargs):
    """UV Sets > Per Instance Sharing > Make Selected Instance Current: the selected instance's UV set becomes the
    shape's current one (the kit's instances share one mesh and its current UV set: unchanged)."""
    _runtime("MakeUVInstanceCurrent", args, kwargs)
    if not [o for o in _shim._selection() if o.type == 'MESH']:
        raise RuntimeError("MakeUVInstanceCurrent: select an instance")
    return None


# --- UV Editor > Stack / Snap ---------------------------------------------------------------------------------------

def texStackShells(*args, **kwargs):
    """UV Editor > Modify > Stack Shells (``texStackShells({})``): the selected shells' centres onto the centre of their
    bounding box; a polyTweakUV in the history (Maya adds one even when nothing moves)."""
    _Flags("texStackShells", kwargs).done()
    from . import cmds_uv_ops3 as uv3
    return uv3._run("texStackShells", "allset.uv_stack", always=True, quiet=True)


def texSnapStackShells(*args, **kwargs):
    """UV Editor > Modify > Snap and Stack (``texSnapStackShells``): each selected UV's shell moved so that UV lands on
    the centre of the selected UVs' bounding box; a polyTweakUV in the history."""
    _Flags("texSnapStackShells", kwargs).done()
    from . import cmds_uv_ops3 as uv3
    return uv3._run("texSnapStackShells", "allset.uv_snap_stack", always=True, quiet=True)


def UVSnapTogether(*args, **kwargs):
    """UV Editor > Modify > Snap Together: with exactly two UVs picked the first one's shell moves onto the second;
    any other pick changes nothing (Maya 2027.3: four UVs, the mesh as it was)."""
    _runtime("UVSnapTogether", args, kwargs)
    from . import cmds_uv_ops3 as uv3
    return uv3._run("UVSnapTogether", "allset.uv_snap_together", quiet=True)


# --- Skin -----------------------------------------------------------------------------------------------------------

def MoveInfluence(*args, **kwargs):
    """Skin > Move Weights to Influences: on the selected skinned vertices the first selected joint's weights go to
    the other selected joints (the kit's Move Weights to Influences)."""
    _runtime("MoveInfluence", args, kwargs)
    try:
        r = bpy.ops.allset.move_skin_weights()
    except RuntimeError as err:
        raise RuntimeError(f"MoveInfluence: {str(err).splitlines()[0].replace('Error: ', '')}") from None
    if 'FINISHED' not in r:
        raise RuntimeError("MoveInfluence: select the skinned vertices, the source joint, then the targets")
    return None


def DeleteSkinLayers(*args, **kwargs):
    """Skin > Layers > Delete Layers (ngSkinTools2): the selected meshes' skin layer data is removed; the skinCluster
    weights stay. The kit keeps no layer data, so the weights are as they were (Maya 2027.3 without layers too)."""
    _runtime("DeleteSkinLayers", args, kwargs)
    if not [o for o in _shim._selection() if o.type == 'MESH']:
        raise RuntimeError("DeleteSkinLayers: select a skinned mesh")
    return None


# --- Mesh Display > Prelight ----------------------------------------------------------------------------------------

def PreflightPolygon(*args, **kwargs):
    """Mesh Display > Prelight: the kit's Prelight (scene lighting baked into the current colour set); a
    polyColorPerVertex node in the history like Maya's."""
    _runtime("PreflightPolygon", args, kwargs)
    from .cmds_poly_ops2 import finish, inputs
    obs = [o for o in _shim._selection() if o.type == 'MESH']
    if not obs:
        raise RuntimeError("PreflightPolygon: select meshes")
    context = bpy.context
    before = {o.name: inputs(o) for o in obs}
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    r = bpy.ops.allset.prelight()
    if 'FINISHED' not in r:
        raise RuntimeError("PreflightPolygon: the bake failed")
    for o in obs:
        finish(context, o, before[o.name], "polyColorPerVertex")
    return None


# --- Interactive vertex-order tools ---------------------------------------------------------------------------------

def _pick_tool(cmd):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        _shim.select(clear=True)
        return None
    fn.__name__ = cmd
    fn.__doc__ = (f"{cmd}: Maya's interactive tool; started from a script it waits for vertex picks with nothing "
                  "selected (Maya 2027.3 GUI: the mesh unchanged).")
    return fn


TransferVertexOrder = _pick_tool("TransferVertexOrder")
ReorderVertex = _pick_tool("ReorderVertex")


def TogglePolyUVsCreateShader(*args, **kwargs):
    """UV Editor > Checker Map toggle: the UV Editor's checkered display (the kit's checker toggle, a display-only
    material on the objects' slots, with a UI); the shading group connections as they were. Headless (Maya's
    mayapy too): nothing changes."""
    _runtime("TogglePolyUVsCreateShader", args, kwargs)
    if not bpy.app.background:
        bpy.ops.allset.checker_toggle()
    return None


def ShowAllPolyComponents(*args, **kwargs):
    """Display > Polygons > Show All Components (Shift+Ctrl+H on components): every hidden vertex, edge and face of
    the selected meshes is shown again (the hotkey's mesh.reveal, without selecting them)."""
    _runtime("ShowAllPolyComponents", args, kwargs)
    import bmesh
    for ob in {o for o in _shim._selection() if o.type == 'MESH'}:
        if ob.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(ob.data)
            for seq in (bm.verts, bm.edges, bm.faces):
                for el in seq:
                    el.hide = False
            bmesh.update_edit_mesh(ob.data)
            continue
        for seq in (ob.data.vertices, ob.data.edges, ob.data.polygons):
            for el in seq:
                el.hide = False
        ob.data.update()
    return None


# --- Stereo: camera sets and links ----------------------------------------------------------------------------------

def createNode(*args, **kwargs):
    """``createNode``; also ``cameraSet`` (a data node)."""
    types = [str(t) for t in _flatten(args)]
    if len(types) == 1 and types[0] in CAMERA_SETS:
        f = _Flags("createNode", kwargs)
        name = f.get("name", "n")
        f.get("skipSelect", "ss", False)
        f.get("shared", "s", False)
        f.done()
        from . import cmds_cov14_ops
        return cmds_cov14_ops._shading_data_node(types[0], name)
    return _BASE["createNode"](*args, **kwargs)


def ls(*args, **kwargs):
    """``ls``; also ``-type cameraSet`` (the data nodes ``createNode cameraSet`` made) and ``-type motionPath`` (the
    kit's motion paths: Follow Path constraints named motionPathN)."""
    kind = kwargs.get("type", kwargs.get("typ"))
    if isinstance(kind, str) and kind in CAMERA_SETS and not args and set(kwargs) <= {"type", "typ"}:
        from . import cmds_r11b_ops
        return sorted(n for n, d in cmds_r11b_ops._nodes().items() if d.get("type") == kind)
    if kind == "motionPath" and not args and set(kwargs) <= {"type", "typ"}:
        from ..operators import motion_path_228 as mp
        found = (mp.find(o) for o in bpy.context.scene.objects)
        return sorted(c.name for c in found if c is not None)
    result = _BASE["ls"](*args, **kwargs)
    if not args and isinstance(result, list) and (set(kwargs) in ({"transforms"}, {"tr"}) and
                                                  (kwargs.get("transforms") or kwargs.get("tr"))
                                                  or (set(kwargs) <= {"type", "typ"} and kind == "transform")):
        result = _with_constraints(result)
    if isinstance(result, list) and result and not any(kwargs.get(k) for k in ("long", "l", "dagPath", "showType",
                                                                               "st", "showNamespace", "sns")):
        return [_underworld(n) for n in result]
    return result


def _with_constraints(names):
    """``ls -transforms`` / ``ls -type transform`` with the constraint nodes (Maya's constraints are transforms),
    each after its constrained object."""
    try:
        cons = [str(c) for c in (_shim.ls(type="constraint") or [])]
    except (ValueError, RuntimeError, TypeError):
        return names
    out = list(names)
    for c in cons:
        if c in out:
            continue
        try:
            owner = (_shim.listRelatives(c, parent=True) or [None])[0]
        except (ValueError, RuntimeError, TypeError):
            owner = None
        at = out.index(owner) + 1 if owner in out else len(out)
        while at < len(out) and out[at] in cons:
            at += 1
        out.insert(at, c)
    return out


def _underworld(name):
    """A motion path's position marker as Maya's ls names it: ``curveShape1->positionMarker1`` (an underworld node of
    the path curve's shape)."""
    if not isinstance(name, str) or "." in name or "->" in name:
        return name
    ob = bpy.data.objects.get(name)
    if ob is None or ob.parent is None or not ob.get("allset_position_marker"):
        return name
    shape = _shim.shape_of(ob.parent)
    return f"{shape}->{name}" if shape else name


def _camera_sets():
    from . import cmds_r11b_ops
    return {n for n, d in cmds_r11b_ops._nodes().items() if d.get("type") in CAMERA_SETS}


def select(*args, **kwargs):
    """``select``; also camera set nodes named with objects (replacing the selection, in the given order)."""
    names = [str(n) for n in _flatten(args)]
    sets = _camera_sets() if names else set()
    if sets & set(names) and not kwargs:
        from . import cmds_nodes
        for n in names:
            if n not in sets:
                _shim._object(n)        # an unknown name fails as Maya's select does
        cmds_nodes.select_nodes(names)
        return None
    return _BASE["select"](*args, **kwargs)


def _stereo(cmd):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        return None
    fn.__name__ = cmd
    fn.__doc__ = (f"Stereo > {'Make' if cmd.startswith('Make') else 'Break'} Links: Maya 2027.3 GUI leaves the selected "
                  "rig and camera set unconnected (no cameraSet in the rig's connections); the selection stays.")
    return fn


MakeStereoLinks = _stereo("MakeStereoLinks")
BreakStereoRigs = _stereo("BreakStereoRigs")


# --- Visualize > Ghosting -------------------------------------------------------------------------------------------

def ghosting(*args, **kwargs):
    """``ghosting <objects> -action ghost|unghost|unghostAll``: the kit's ghosts (Visualize > Ghost Selected /
    Unghost Selected / Unghost All) and the transforms' ``.ghosting``. ``-query`` fails as in Maya 2027.3
    ("Ghosting 'Query' action did not have anything to do", with Maya's trailing newline)."""
    f = _Flags("ghosting", kwargs)
    query = f.get("query", "q", False)
    action = f.get("action", "a")
    f.get("allGhostedObjects", "ago", False)
    f.done()
    if query:
        raise RuntimeError("Ghosting 'Query' action did not have anything to do\n")
    from ..ui import ghosting as gh
    obs = _shim._objects(args) if list(_flatten(args)) else []
    act = str(action or "ghost")
    if act == "ghost":
        done = gh.ghost(obs, {**gh.editor_values(), "hierarchy": False})
        value = True
    elif act == "unghost":
        done = gh.unghost(obs, hierarchy=False)
        value = False
    elif act == "unghostAll":
        done = [o for o in bpy.context.scene.objects if _ghosted(o)]
        gh.unghost_all()
        value = False
    else:
        raise RuntimeError(f"ghosting: unknown action '{act}'")
    for ob in done:
        _shim.setAttr(ob.name + ".ghosting", value)
    gh._changed()
    return None


def _ghosted(ob):
    try:
        return bool(ob.allset_ghost.enabled) or bool(_shim.getAttr(ob.name + ".ghosting"))
    except (ValueError, RuntimeError, TypeError, AttributeError):
        return False


# --- Constrain > Set Motion Path Key ---------------------------------------------------------------------------------

def setKeyPath(*args, **kwargs):
    """Constrain > Set Motion Path Key (``setKeyPath``) on the objects (else the selection). An object on a motion
    path gets a key there (the kit's Set Motion Path Key: an edit point and a uValue key at the current time). On an
    object without one the first key keeps its world position and time; the second makes Maya's path: ``curveN``
    through both positions, ``motionPathN`` (fraction mode, follow, front X, up Y as Maya's menu) keyed from the
    earlier time to the later one, a positionMarker at each key."""
    _Flags("setKeyPath", kwargs).done()
    from ..operators import motion_path_228 as mp
    context = bpy.context
    scene = context.scene
    frame = float(scene.frame_current + scene.frame_subframe)
    obs = _shim._objects(args)
    if not obs:
        raise RuntimeError("setKeyPath: select an object")
    made = []
    for ob in obs:
        c = mp.find(ob)
        if c is not None and c.target is not None:
            mp.set_path_key(context, ob, frame)
            continue
        pos = [float(v) for v in _shim.xform(ob.name, query=True, worldSpace=True, translation=True)]
        first = ob.get(PATH_KEY_PROP)
        first = list(first) if first is not None else None
        if not first or abs(float(first[0]) - frame) < 1e-6:
            ob[PATH_KEY_PROP] = [frame] + pos
            continue
        keys = sorted([(float(first[0]), [float(v) for v in first[1:4]]), (frame, pos)])
        crv = _shim.curve(degree=1, point=[keys[0][1], keys[1][1]])
        _shim.setAttr(ob.name + ".translate", 0.0, 0.0, 0.0)
        made.append(_shim.pathAnimation(ob.name, curve=crv, startTimeU=keys[0][0], endTimeU=keys[1][0],
                                        fractionMode=True, follow=True, followAxis="x", upAxis="y",
                                        worldUpType="vector", worldUpVector=(0.0, 1.0, 0.0)))
        del ob[PATH_KEY_PROP]
    _shim.select([o.name for o in obs])
    return None


def _markers(cmd, visible):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        from ..operators import motion_path_228 as mp
        for ob in bpy.context.scene.objects:
            if ob.get(mp.MARKER_PROP) is not None:
                _shim.setAttr(ob.name + ".visibility", visible)
                if not visible:
                    ob.select_set(False)
        return None
    fn.__name__ = cmd
    fn.__doc__ = f"Display > {'Show' if visible else 'Hide'} > Markers: the motion paths' position markers' visibility."
    return fn


HideMarkers = _markers("HideMarkers", False)
ShowMarkers = _markers("ShowMarkers", True)


# --- Animation > Create Constraint Clip / Create Expression Clip ----------------------------------------------------

def _character_of_selection(scene):
    from ..operators import character_sets as cs
    cur = cs.current(scene)
    if cur is not None:
        return cur
    picked = {o for o in _shim._selection()}
    return next((ks for ks in cs.characters(scene) if any(p.id in picked for p in ks.paths)), None)


def _driven_clip(cmd, base):
    def fn(*args, **kwargs):
        _runtime(cmd, args, kwargs)
        from ..operators import trax_clips as tc
        scene = bpy.context.scene
        ks = _character_of_selection(scene)
        if ks is None:
            raise RuntimeError(f"{cmd}: select a character's object or set a current character")
        members = []
        for p in ks.paths:
            if isinstance(p.id, bpy.types.Object) and p.id not in members:
                members.append(p.id)
        if not members:
            raise RuntimeError(f"{cmd}: the character has no object attributes")
        r0, r1 = float(scene.frame_start), float(scene.frame_end)
        inst = tc.clip_name(scene, f"{base}1")
        act = bpy.data.actions.new(inst + tc.SOURCE_SUFFIX)
        act[tc.SOURCE] = 1
        act[tc.CHARACTER] = ks.bl_label
        act.use_fake_user = True
        act.use_frame_range = True
        act.frame_start, act.frame_end = r0, max(r1, r0 + 1.0)
        for ob in members:
            slot = act.slots.new(id_type='OBJECT', name=ob.name)
            tc.place(scene, ob, act, slot, inst, r0)
        return [inst]
    fn.__name__ = cmd
    fn.__doc__ = (f"Animation > Create {'Constraint' if base == 'constraint' else 'Expression'} Clip: a Trax clip "
                  f"``{base}N`` (source ``{base}NSource``) over the playback range on the selected object's "
                  f"character; the {'constraint' if base == 'constraint' else 'expression'} keeps driving the "
                  "attributes (the clip holds no keys).")
    return fn


CreateConstraintClip = _driven_clip("CreateConstraintClip", "constraint")
CreateExpressionClip = _driven_clip("CreateExpressionClip", "expr")


# --- Hypershade > Convert to File Texture ----------------------------------------------------------------------------

# extensions Blender writes -> its file format; others (Maya's .iff) are written as PNG next to them
_IMAGE_FORMATS = {".png": 'PNG', ".jpg": 'JPEG', ".jpeg": 'JPEG', ".tif": 'TIFF', ".tiff": 'TIFF', ".exr": 'OPEN_EXR',
                  ".tga": 'TARGA', ".bmp": 'BMP'}
BAKE_SAMPLES = 4


def _material_for(node):
    mat = bpy.data.materials.get(node)
    if mat is not None:
        return mat
    return next((m for m in bpy.data.materials if m.node_tree is not None and m.node_tree.nodes.get(node)), None)


def _bake_colour(ob, mat, image):
    """The material's Color (the colour itself, unlit: ``operators/material.color_socket``) on ``ob``'s UVs into
    ``image``: a Cycles Emit bake through a temporary Emission shader, the material's output restored after."""
    import os
    from ..operators import material as kit_material
    context = bpy.context
    scene = context.scene
    tree = mat.node_tree
    sock = kit_material.color_socket(mat)
    out = next((n for n in tree.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None) or \
        next((n for n in tree.nodes if n.type == 'OUTPUT_MATERIAL'), None)
    if sock is None or out is None:
        raise RuntimeError(f"convertSolidTx: {mat.name} has no colour to bake")
    surface = out.inputs["Surface"]
    old_from = surface.links[0].from_socket if surface.is_linked else None
    emit = tree.nodes.new('ShaderNodeEmission')
    tmp = tree.nodes.new('ShaderNodeTexImage')
    tmp.image = image
    if sock.is_linked:
        tree.links.new(sock.links[0].from_socket, emit.inputs["Color"])
    else:
        emit.inputs["Color"].default_value = tuple(sock.default_value)
    tree.links.new(emit.outputs["Emission"], surface)
    keep_active = tree.nodes.active
    tree.nodes.active = tmp
    saved = (scene.render.engine, scene.cycles.samples, scene.render.bake.target)
    keep_sel = [o for o in context.view_layer.objects if o.select_get()]
    keep_obj = context.view_layer.objects.active
    try:
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        for o in keep_sel:
            o.select_set(False)
        ob.select_set(True)
        context.view_layer.objects.active = ob
        scene.render.engine = 'CYCLES'
        scene.cycles.samples = BAKE_SAMPLES
        scene.render.bake.target = 'IMAGE_TEXTURES'
        bpy.ops.object.bake(type='EMIT', margin=0)
    finally:
        scene.render.engine, scene.cycles.samples, scene.render.bake.target = saved
        if old_from is not None:
            tree.links.new(old_from, surface)
        tree.nodes.remove(emit)
        tree.nodes.active = keep_active
        tree.nodes.remove(tmp)
        ob.select_set(False)
        for o in keep_sel:
            o.select_set(True)
        context.view_layer.objects.active = keep_obj
    os.makedirs(os.path.dirname(image.filepath_raw) or ".", exist_ok=True)
    image.save()


def convertSolidTx(*args, **kwargs):
    """Hypershade > Convert to File Texture (``convertSolidTx <material.attr | texture> <objects>``): the material's
    colour baked on each object's UVs (unlit, ``-resolutionX`` x ``-resolutionY``, default 256) into
    ``-fileImageName`` and a new ``fileN`` texture node reading it; returns the file nodes. Blender writes no Maya IFF:
    a ``.iff`` name is written as PNG with ``.png`` added. The selection stays."""
    import os
    f = _Flags("convertSolidTx", kwargs)
    rx = int(f.get("resolutionX", "rx", 256))
    ry = int(f.get("resolutionY", "ry", 256))
    fin = f.get("fileImageName", "fin")
    for long, short in (("antiAlias", "aa"), ("backgroundMode", "bm"), ("backgroundColor", "bc"),
                        ("fillTextureSeams", "fts"), ("fullUvRange", "fur"), ("uvRange", "uvr"),
                        ("fileFormat", "fil"), ("force", "f"), ("alpha", "al"), ("shadows", "sh"),
                        ("reuseDepthMap", "rdm"), ("doubleSided", "ds"), ("componentRange", "cr"),
                        ("samplePlane", "sp"), ("camera", "cam"), ("uvSetName", "uv")):
        f.get(long, short)
    f.done()
    names = [str(n) for n in _flatten(args)]
    if len(names) < 2:
        raise RuntimeError("convertSolidTx: give the attribute (or texture) and the objects")
    mat = _material_for(names[0].split(".", 1)[0])
    if mat is None or mat.node_tree is None:
        raise RuntimeError(f"convertSolidTx: no shading network for {names[0]}")
    obs = [_shim._object(n) for n in names[1:]]
    keep = _sel_names()
    out = []
    for ob in obs:
        if ob.type != 'MESH':
            raise RuntimeError(f"convertSolidTx: {ob.name} is not a mesh")
        path = str(fin) if fin else os.path.join(bpy.app.tempdir or ".", f"{mat.name}-{ob.name}.png")
        root, ext = os.path.splitext(path)
        if ext.lower() not in _IMAGE_FORMATS:
            path, ext = path + ".png", ".png"
        image = bpy.data.images.new(os.path.basename(path), rx, ry, alpha=False)
        image.filepath_raw = path
        image.file_format = _IMAGE_FORMATS[ext.lower()]
        _bake_colour(ob, mat, image)
        node = _shim.shadingNode("file", asTexture=True)
        _shim.setAttr(f"{node}.fileTextureName", path, type="string")
        out.append(node)
    _shim.select(clear=True)
    if keep:
        _shim.select(keep)
    return out


# --- File > Increment and Save --------------------------------------------------------------------------------------

def IncrementAndSave(*args, **kwargs):
    """File > Increment and Save: Maya's default (incremental save off) saves the scene under its own name."""
    _runtime("IncrementAndSave", args, kwargs)
    if not _shim.file(query=True, sceneName=True):
        raise RuntimeError("IncrementAndSave: save the scene first")
    _shim.file(save=True, force=True)
    return None
