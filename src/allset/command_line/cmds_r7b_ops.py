# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, Maya parity round 7 (modeling / deformer commands):

- polyUnsmooth = Mesh > Unsmooth (operators/poly_unsmooth.py): one or more smoothing levels taken back off, the UV
  layout of before the smooth; returns [polyUnsmoothN].
- CreateJiggleDeformer = Deform > Jiggle > Jiggle Deformer (default options) on the selection: jiggleN on each mesh;
  like Maya the jiggle's disk cache node jiggleNCache ends up selected (a non-DAG node beside the objects).
  ``nodeType`` / ``objExists`` know that node (diskCache).
- SetKeyframeForVertexColor = Mesh Display > Set Keyframe for Vertex Color on the selection (``allset.color_keyframe``).
  Its curves (operators/color_sets_maya.py ``key_curve_names``): ``ls -type animCurve``
  / animCurveTU and ``listHistory`` (after the creation node, like Maya) list them, ``nodeType`` / ``objExists`` know
  them (animCurveTU).

Loaded by cmds_shim.py (``__all__`` are new commands, ``_extend_shim`` keeps the commands it wraps)."""

import bpy

from . import cmds_shim as _shim
from . import cmds_poly_ops2 as _ops2
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _ignored, _whole_or_faces

__all__ = ["polyUnsmooth", "CreateJiggleDeformer", "SetKeyframeForVertexColor", "nodeType", "objExists", "ls",
           "listHistory"]

_BASE = {}


def _extend_shim():
    """Keep the commands this module wraps (as registered before it)."""
    for name in ("nodeType", "objExists", "ls", "listHistory"):
        _BASE.setdefault(name, getattr(_shim, name))


def _runtime(cmd, args, kwargs):
    _Flags(cmd, kwargs).done()
    if list(_flatten(args)):
        raise TypeError(f"{cmd} takes no arguments (it works on the selection)")


def polyUnsmooth(*args, **kwargs):
    """``polyUnsmooth pCube1 -divisionLevels 1`` = Mesh > Unsmooth (``allset.unsmooth``); returns [polyUnsmoothN]."""
    f = _Flags("polyUnsmooth", kwargs)
    levels = int(f.get("divisionLevels", "dl", 1))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyUnsmooth", (("caching", "cch", None), ("nodeState", "nds", None),
                                 ("replaceOriginal", "rpo", None)))
    f.done()
    return _whole_or_faces("polyUnsmooth", args, lambda: bpy.ops.allset.unsmooth(division_levels=levels), ch)


def CreateJiggleDeformer(*args, **kwargs):
    """Deform > Jiggle > Jiggle Deformer on the selected meshes / vertices (``allset.jiggle``); jiggleNCache selected."""
    _runtime("CreateJiggleDeformer", args, kwargs)
    from .cmds_nodes import select_nodes
    obs = [o for o in _shim._selection() if o.type == 'MESH']
    before = {(o.name, m.name) for o in obs for m in o.modifiers}
    _ops2.call("allset.jiggle", "CreateJiggleDeformer")
    made = [m for o in obs for m in o.modifiers if (o.name, m.name) not in before]
    caches = []
    for m in made:
        cache = getattr(m, "bake_directory", "") or ""
        name = cache[2:] if cache.startswith("//") else m.name + "Cache"
        if name not in caches:
            caches.append(name)
    if caches:
        select_nodes(caches)


def SetKeyframeForVertexColor(*args, **kwargs):
    """Mesh Display > Set Keyframe for Vertex Color: keys the current colour set's colours of the selected vertices /
    faces (or meshes) at the current time."""
    _runtime("SetKeyframeForVertexColor", args, kwargs)
    _ops2.call("allset.color_keyframe", "SetKeyframeForVertexColor")


def _disk_cache(name):
    """A menu-made jiggle's disk cache node ``name`` (jiggle1Cache: its modifier's bake folder //jiggle1Cache)."""
    name = str(name).split(".")[0].rsplit("|", 1)[-1]
    if not name.endswith("Cache"):
        return False
    for ob in bpy.context.scene.objects:
        for md in getattr(ob, "modifiers", ()):
            if md.type == 'NODES' and md.name.startswith("jiggle") and \
                    (getattr(md, "bake_directory", "") or "") == "//" + name:
                return True
    return False


def _color_curves():
    from ..operators import color_sets_maya
    out = []
    for ob in bpy.context.scene.objects:
        if ob.type == 'MESH' and ob.data.animation_data is not None:
            out += [n for n in color_sets_maya.key_curve_names(ob) if n not in out]
    return out


def _color_curve(name):
    name = str(name).split(".")[0].rsplit("|", 1)[-1]
    return "__vertexFaceColor_" in name and name in _color_curves()


def nodeType(*args, **kwargs):
    """``nodeType``; also the jiggle's disk cache node (diskCache) and the vertex colour key curves (animCurveTU)."""
    names = list(_flatten(args))
    if len(names) == 1 and not kwargs:
        if _disk_cache(names[0]):
            return "diskCache"
        if _color_curve(names[0]):
            return "animCurveTU"
    return _BASE["nodeType"](*args, **kwargs)


def objExists(name, **kwargs):
    """``objExists``; also the jiggle's disk cache node and the vertex colour key curves."""
    if not kwargs and (_disk_cache(name) or _color_curve(name)):
        return True
    return _BASE["objExists"](name, **kwargs)


def ls(*args, **kwargs):
    """``ls``; ``-type animCurve`` / ``animCurveTU`` (no names) also lists the vertex colour key curves."""
    res = _BASE["ls"](*args, **kwargs)
    typ = kwargs.get("type", kwargs.get("typ"))
    if typ in ("animCurve", "animCurveTU") and not list(_flatten(args)) and set(kwargs) <= {"type", "typ"}:
        res = list(res or [])
        res += [n for n in _color_curves() if n not in res]
    return res


def listHistory(*args, **kwargs):
    """``listHistory``; a shape's vertex colour key curves follow its history, like Maya's (golden 1511)."""
    out = _BASE["listHistory"](*args, **kwargs)
    if kwargs.get("future", kwargs.get("f", False)) or not out:
        return out
    from ..operators import color_sets_maya
    try:
        obs = _shim._objects(args)
    except (ValueError, RuntimeError):
        return out
    out = list(out)
    for ob in obs:
        out += [n for n in color_sets_maya.key_curve_names(ob) if n not in out]
    return out
