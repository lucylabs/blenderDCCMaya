# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, misc commands and flags on top of the earlier modules (wrappers, outermost):

- ``deleteAttr node.attr`` / ``deleteAttr node -attribute a`` (Modify > Delete Attribute): the user attribute with its
  keys and driver.
- ``distanceDimension -sp -ep`` (Create > Measure Tools > Distance Tool, ``operators/distance_tool.measure``): two
  locators (an existing locator at a point is reused) and ``distanceDimensionN`` (shape ``distanceDimensionShapeN``,
  type distanceDimShape); returns the shape. ``getAttr <dd>.distance`` / ``.startPoint`` / ``.endPoint``.
- ``annotate obj -tx text -p x y z`` (Create > Annotation): ``annotationN`` (shape ``annotationShapeN``, type
  annotationShape) at the point, pointing at ``obj``; returns Maya's ``"annotationShapeN "`` (with Maya's trailing
  space). ``getAttr <ann>.text``. The kit draws no annotation text in the viewport.
- ``color [-ud N | -rgb r g b]`` (Display > Wireframe Color, ``operators/wire_color.color``); ``getAttr
  .useObjectColor`` / ``.objectColor`` / ``.wireColorRGB``.
- ``undoInfo`` / ``undo`` / ``redo``: Blender's undo stack. Maya makes every command an undo step; here a step is
  pushed after each top-level command only while recording is on, which ``undoInfo -state 1`` (or ``-swf 1``)
  turns on (off by default: no per-command undo pushes for scripts that never undo). ``-q -st`` / ``-swf`` query it,
  ``-openChunk`` / ``-closeChunk`` make the commands between them one step, ``-uqe`` / ``-un`` / ``-rn`` / ``-l`` /
  ``-infinity`` / ``-flush`` / ``-pq`` are accepted. Query commands (``-q``, ls, getAttr ...) push no step.
- ``xform -zeroTransformPivots`` (Modify > Zero Pivot: the pivots back on the transform's origin, nothing moves) and
  ``xform -rotateOrder o [-preserve]`` (Modify > Reorder Rotation: ``-p`` keeps the orientation).
- ``playbackOptions -loop once|oscillate|continuous`` and ``-q -loop`` (Playback > Playback Looping, the scene's
  ``allset_playback_loop``).
- ``ls -type animCurve`` (/ animCurveTL / TA / TU): the scene's transform channel curves (Maya names
  ``<node>_<attribute>``).
- ``camera -name n``: Maya names the camera ``n`` plus the next free number (``-n shot`` -> shot1 / shotShape1).
"""

import bpy
from mathutils import Vector

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten

_OLD = {}

DD_SHAPE = "distanceDimShape"
ANN_SHAPE = "annotationShape"
ANN_TEXT = "allset_annotation_text"
ANN_TARGET = "allset_annotation_target"


def _node_attr(attr):
    """(object, attribute) of ``"node.attr"`` (Maya tolerates the space ``annotate`` leaves after the name)."""
    if not isinstance(attr, str) or "." not in attr:
        return None, None
    node, name = attr.strip().rsplit("|", 1)[-1].split(".", 1)
    try:
        return _shim._object(node.strip()), name
    except (ValueError, RuntimeError):
        return None, None


# --- deleteAttr -------------------------------------------------------------------------------------------------------

def deleteAttr(*args, **kwargs):
    """Maya ``deleteAttr``: remove user attributes (``node.attr`` or ``node -attribute attr``) with their keys and
    drivers. Returns None."""
    from . import cmds_attr_ops
    from ..ui import channel_box as cb
    f = _Flags("deleteAttr", kwargs)
    attr = f.get("attribute", "at")
    f.done()
    names = list(_flatten(args))
    pairs = []
    for n in names:
        s = str(n)
        if "." in s:
            node, a = s.split(".", 1)
            pairs.append((_shim._object(node), a))
        else:
            if attr is None:
                raise RuntimeError("deleteAttr: give node.attribute or -attribute")
            pairs.append((_shim._object(s), attr))
    if not names:
        if attr is None:
            raise RuntimeError("deleteAttr: give node.attribute or -attribute")
        pairs = [(ob, attr) for ob in _shim._selection()]
    for ob, a in pairs:
        if a not in ob.keys() or a not in cmds_attr_ops.user_attrs(ob):
            raise RuntimeError(f"deleteAttr: {ob.name}.{a} is not a user-defined attribute")
        key = cb.CUSTOM_PREFIX + a
        ad = ob.animation_data
        fc = cb.driver(ob, key)
        if fc is not None and ad is not None:
            ad.drivers.remove(fc)
        fc = cb.fcurve(ob, key)
        if fc is not None:
            cb._fcurves(ob).remove(fc)
        del ob[a]
        data = cmds_attr_ops.meta(ob)
        if a in data:
            del data[a]
            cmds_attr_ops.set_meta(ob, data)
    return None


# --- distanceDimension / annotate --------------------------------------------------------------------------------------

def _world(p):
    return _shim.from_maya([_shim._to_bu(float(x)) for x in p])


def _maya_point(v):
    return [_shim._from_bu(x) for x in _shim.to_maya(v)]


def distanceDimension(*args, **kwargs):
    """Create > Measure Tools > Distance Tool as a command: ``-startPoint`` / ``-endPoint`` (world). Returns the
    distanceDimension shape name."""
    from ..operators import distance_tool
    f = _Flags("distanceDimension", kwargs)
    sp = f.get("startPoint", "sp")
    ep = f.get("endPoint", "ep")
    f.done()
    if args or sp is None or ep is None:
        raise RuntimeError("distanceDimension: give -startPoint and -endPoint")
    context = bpy.context
    _object_mode()
    a, b, dd = distance_tool.measure(context, _world(sp), _world(ep))
    for o in (a, b, dd):
        _shim.new_rotation_mode(o)
    dd["allset_shape_type"] = DD_SHAPE
    dd["allset_shape_name"] = _shim.shape_name_for(dd.name)
    _shim._view_layer()
    return dd["allset_shape_name"]


def annotate(*args, **kwargs):
    """Create > Annotation as a command: ``annotate <object> -text t -point x y z``. Returns Maya's
    ``"annotationShapeN "``."""
    from ..operators import naming
    f = _Flags("annotate", kwargs)
    text = f.get("text", "tx", "")
    point = f.get("point", "p")
    f.done()
    names = list(_flatten(args))
    target = _shim._object(names[0]) if names else None
    _object_mode()
    context = bpy.context
    ob = bpy.data.objects.new("annotation", None)
    ob.empty_display_type = 'PLAIN_AXES'
    ob.empty_display_size = 0.0
    layer = context.view_layer.active_layer_collection
    (layer.collection if layer is not None else context.scene.collection).objects.link(ob)
    naming.apply_maya_name(ob, "annotation", rename_data=False)
    _shim.new_rotation_mode(ob)
    if point is not None:
        ob.location = _world(point)
    elif target is not None:
        context.view_layer.update()
        ob.location = target.matrix_world.translation + Vector((0.0, 0.0, _shim._to_bu(1.0)))
    ob["allset_shape_type"] = ANN_SHAPE
    ob["allset_shape_name"] = _shim.shape_name_for(ob.name)
    ob[ANN_TEXT] = str(text)
    if target is not None:
        ob[ANN_TARGET] = target
    _shim._select_only([ob])
    return ob["allset_shape_name"] + " "


# --- color ------------------------------------------------------------------------------------------------------------

def color(*args, **kwargs):
    """Display > Wireframe Color as a command: ``-userDefined N`` (1-8), ``-rgbColor r g b``, neither = default."""
    from ..operators import wire_color
    f = _Flags("color", kwargs)
    ud = f.get("userDefined", "ud")
    rgb = f.get("rgbColor", "rgb")
    f.done()
    obs = _shim._objects(args)
    if ud is not None and not 1 <= int(ud) <= wire_color.USER_COUNT:
        raise RuntimeError("color: -userDefined takes 1 to 8")
    wire_color.color(obs, ud=ud, rgb=rgb)
    return None


# --- getAttr on the nodes above ----------------------------------------------------------------------------------------

def _get_extra(ob, name):
    """Value of attribute ``name`` this module adds, else KeyError."""
    from ..operators import distance_tool, wire_color
    st = ob.get("allset_shape_type") if ob.data is None else None
    if st == DD_SHAPE:
        a, b = distance_tool.ends(ob)
        if name in ("distance", "dist"):
            d = distance_tool.distance(ob)
            return d if d is not None else 0.0
        if name in ("startPoint", "sp") and a is not None:
            return [tuple(_maya_point(a.matrix_world.translation))]
        if name in ("endPoint", "ep") and b is not None:
            return [tuple(_maya_point(b.matrix_world.translation))]
    if st == ANN_SHAPE and name in ("text", "tx"):
        return str(ob.get(ANN_TEXT, ""))
    if name in ("useObjectColor", "uoc", "objectColor", "oc", "wireColorRGB", "wfcc"):
        s = wire_color._object_state(ob)
        if name in ("useObjectColor", "uoc"):
            return int(s["use"])
        if name in ("objectColor", "oc"):
            return int(s["index"])
        return [tuple(float(c) for c in s["rgb"])]
    raise KeyError(name)


def _wrap_get_attr(old):
    def getAttr(attr, *args, **kwargs):
        if not args and not kwargs:
            ob, name = _node_attr(attr)
            if ob is not None:
                try:
                    return _get_extra(ob, name)
                except KeyError:
                    pass
        return old(attr, *args, **kwargs)
    return getAttr


# --- undo -------------------------------------------------------------------------------------------------------------

_UNDO = {"on": False, "chunk": 0, "pushed": False}
# commands that change nothing: no undo step after them
_READ_ONLY = {"ls", "getAttr", "objExists", "listRelatives", "listAttr", "listHistory", "listConnections", "nodeType",
              "objectType", "pointPosition", "polyEvaluate", "attributeQuery", "about", "undoInfo", "undo", "redo",
              "keyframe", "polyInfo", "exactWorldBoundingBox", "getPanel", "filterExpand", "selectedNodes",
              "referenceQuery", "namespaceInfo", "sets_query", "findKeyframe", "polyListComponentConversion",
              "connectionInfo", "isConnected", "listSets", "pluginInfo", "currentUnit_query"}


def _push(name="maya.cmds"):
    try:
        bpy.ops.ed.undo_push(message=str(name))
    except RuntimeError:
        pass


def _after_command(name, kwargs):
    if not _UNDO["on"] or _UNDO["chunk"] or name in _READ_ONLY:
        return
    if kwargs.get("query") or kwargs.get("q"):
        return
    _push(name)


def undoInfo(*args, **kwargs):
    """Maya ``undoInfo``: ``-state`` / ``-stateWithoutFlush`` turn per-command undo steps on / off (query with
    ``-q``), ``-openChunk`` / ``-closeChunk`` group commands into one step."""
    f = _Flags("undoInfo", kwargs)
    query = f.get("query", "q", False)
    state = f.get("state", "st")
    swf = f.get("stateWithoutFlush", "swf")
    ock = f.get("openChunk", "ock", False)
    cck = f.get("closeChunk", "cck", False)
    f.get("chunkName", "cn")
    infinity = f.get("infinity", "infinity")
    length = f.get("length", "l")
    uqe = f.get("undoQueueEmpty", "uqe", False)
    un = f.get("undoName", "un")
    rn = f.get("redoName", "rn")
    f.get("flushQueue", "fq", False)
    f.get("printQueue", "pq", False)
    f.get("printRedoQueue", "prq", False)
    f.done()
    if args:
        raise TypeError("undoInfo takes no objects")
    if query:
        if state is not None or swf is not None:
            return bool(_UNDO["on"])
        if infinity is not None:
            return False
        if length is not None:
            return int(bpy.context.preferences.edit.undo_steps)
        if uqe:
            return not _UNDO["pushed"]
        if un is not None or rn is not None:
            return ""
        return bool(_UNDO["on"])
    on = state if state is not None else swf
    if on is not None:
        if bool(on) and not _UNDO["on"]:
            _push("undoInfo")          # the state the first undo goes back to
        _UNDO["on"] = bool(on)
    if ock:
        _UNDO["chunk"] += 1
    if cck and _UNDO["chunk"]:
        _UNDO["chunk"] -= 1
        if not _UNDO["chunk"] and _UNDO["on"]:
            _push("chunk")
    return None


def _run_undo(op):
    if bpy.context.mode != 'OBJECT':
        _object_mode()
    try:
        r = getattr(bpy.ops.ed, op)()
    except RuntimeError as ex:
        raise RuntimeError(f"{op}: {ex}")
    if r != {'FINISHED'}:
        from .runner import message
        message("WARNING", f"There are no more commands to {op}.")
    _shim._view_layer()


def undo(*args, **kwargs):
    """Maya ``undo``: one step back on Blender's undo stack."""
    _Flags("undo", kwargs).done()
    _run_undo("undo")
    return None


def redo(*args, **kwargs):
    """Maya ``redo``: one step forward on Blender's undo stack."""
    _Flags("redo", kwargs).done()
    _run_undo("redo")
    return None


# --- xform -ztp / -roo ---------------------------------------------------------------------------------------------

def _object_mode():
    if bpy.context.mode != 'OBJECT' and bpy.context.view_layer.objects.active is not None:
        bpy.ops.object.mode_set(mode='OBJECT')


def _wrap_xform(old):
    def xform(*args, **kwargs):
        kw = dict(kwargs)
        query = kw.get("query", kw.get("q", False))
        ztp = kw.pop("zeroTransformPivots", kw.pop("ztp", False))
        roo = None if query else kw.pop("rotateOrder", kw.pop("roo", None))
        preserve = kw.pop("preserve", kw.pop("p", False)) if roo is not None else False
        if not ztp and roo is None:
            return old(*args, **kwargs)
        from .cmds_rig import _is_joint
        names = [n for n in _flatten(args)]
        if any(isinstance(n, str) and _is_joint(n) for n in names):
            raise RuntimeError("xform: -zeroTransformPivots / -rotateOrder on joints is not supported")
        obs = _shim._objects(args)
        if roo is not None:
            order = str(roo).lower()
            if order not in _shim.MAYA_ORDERS:
                raise RuntimeError(f"xform: unknown rotate order '{roo}'")
            if preserve:
                from ..operators.modify_maya import reorder_rotation
                reorder_rotation(obs, order)
            else:
                for ob in obs:
                    _shim.setAttr(f"{ob.name}.rotateOrder", _shim.MAYA_ORDERS.index(order))
        if ztp:
            from ..operators import pivot
            for ob in obs:
                bpy.context.view_layer.update()
                pivot.reset_pivot(ob, True, True)
        rest = {k: v for k, v in kw.items() if k not in ("worldSpace", "ws", "objectSpace", "os", "relative", "r",
                                                         "absolute", "a")}
        if rest:
            return old(*args, **kw)
        _shim._view_layer()
        return None
    return xform


# --- playbackOptions -loop --------------------------------------------------------------------------------------------

_LOOPS = {"once": 'ONCE', "oscillate": 'OSCILLATE', "continuous": 'CONTINUOUS'}


def _wrap_playback_options(old):
    def playbackOptions(*args, **kwargs):
        kw = dict(kwargs)
        if "loop" not in kw and "l" not in kw:
            return old(*args, **kwargs)
        loop = kw.pop("loop", kw.pop("l", None))
        scene = bpy.context.scene
        if kw.get("query") or kw.get("q"):
            return {v: k for k, v in _LOOPS.items()}.get(getattr(scene, "allset_playback_loop", 'CONTINUOUS'),
                                                         "continuous")
        value = _LOOPS.get(str(loop).lower())
        if value is None:
            raise RuntimeError(f"playbackOptions: -loop takes once, oscillate or continuous, not '{loop}'")
        if hasattr(scene, "allset_playback_loop"):
            scene.allset_playback_loop = value
        rest = {k: v for k, v in kw.items() if k not in ("edit", "e")}
        return old(*args, **rest) if rest else None
    return playbackOptions


# --- camera -name -----------------------------------------------------------------------------------------------------

def _wrap_camera(old):
    def camera(*args, **kwargs):
        kw = dict(kwargs)
        name = kw.pop("name", kw.pop("n", None))
        if name is None or kw.get("query") or kw.get("q") or kw.get("edit") or kw.get("e"):
            return old(*args, **kwargs)
        out = old(*args, **kw)
        from ..operators import naming
        ob = _shim._object(out[0])
        base = str(name)
        taken = {o.name for o in bpy.data.objects if o is not ob} | set(_shim.DEFAULT_CAMERAS)
        if base[-1:].isdigit() and base not in taken:
            # a name ending in a number is kept as given; the shape is numbered from 1 (cam2 / cam2Shape1, p1919)
            _shim.set_name(ob, base, shape=False)
            if ob.data is not None:
                ob.data.name = f"{base}Shape1"
            return [ob.name, _shim.shape_of(ob)]
        n = naming.next_number(base, taken)
        _shim.set_name(ob, f"{base}{n}", shape=False)
        if ob.data is not None:
            ob.data.name = f"{base}Shape{n}"
        return [ob.name, _shim.shape_of(ob)]
    return camera


# --- ls -type animCurve --------------------------------------------------------------------------------------------

_ANIM_CURVES = ("animCurve", "animCurveTL", "animCurveTA", "animCurveTU", "animCurveTT")


def _wrap_ls(old):
    def ls(*args, **kwargs):
        typ = kwargs.get("type", kwargs.get("typ"))
        if (isinstance(typ, str) and typ in _ANIM_CURVES and not list(_flatten(args)) and
                set(kwargs) <= {"type", "typ"}):
            out = []
            for ob in bpy.context.scene.objects:
                if ob.animation_data is None or ob.name in _shim.DEFAULT_CAMERAS:
                    continue
                for n in _shim.listConnections(ob.name, type=typ) or ():
                    if n not in out:
                        out.append(n)
            return out
        return old(*args, **kwargs)
    return ls


# --- registration -----------------------------------------------------------------------------------------------------

def _extend_shim():
    for name, wrap in (("getAttr", _wrap_get_attr), ("xform", _wrap_xform), ("ls", _wrap_ls),
                       ("playbackOptions", _wrap_playback_options), ("camera", _wrap_camera)):
        old = getattr(_shim, name, None)
        if old is None:
            continue
        fn = wrap(old)
        fn.__name__, fn.__doc__, fn.__wrapped__ = name, old.__doc__, old
        setattr(_shim, name, fn)
    _shim.AFTER_COMMAND.append(_after_command)


__all__ = ["deleteAttr", "distanceDimension", "annotate", "color", "undoInfo", "undo", "redo"]
