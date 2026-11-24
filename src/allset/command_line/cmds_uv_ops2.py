# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, UV commands of the UV menu / UV Editor that work on the mesh's UVs directly (BMesh, the
kit's UV helpers): polyMapDel (Delete UVs), polyMergeUV (Merge UVs), polyMapSew (Sew UV Edges),
polyContourProjection (Contour Stretch), polyForceUV -unitize (Unitize) and the runtime commands DeleteUVs, SplitUV
(Split UVs) and CreateUVShellAlongBorder (Create UV Shell). Each leaves Maya's history node (polyMapDelN, polyMergeUVN,
polyMapSewN, polyContourProjN, polyTweakUVN, polyMapCutN).

Delete UVs: Blender keeps a UV on every face corner, so a face without UVs is noted in a face attribute
(``uv_modify.UNMAPPED``) and its corners collapse to 0,0; polyEvaluate -uv and the Maya UV ids leave it out."""

import bmesh
import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten
from .cmds_poly_ops import _history, _ignored
from .cmds_poly_ops2 import _COMP, finish, inputs, targets
from .cmds_uv_ops import _CACHE, _tweak, _uv_targets, uv_points


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


class _Bm:
    """The object's mesh as BMesh (``bm``, active UV layer ``uv``, ``loops`` = BMLoops by mesh loop index), written
    back on a clean exit."""

    def __init__(self, ob, cmd):
        self.ob, self.cmd = ob, cmd

    def __enter__(self):
        self.bm = bmesh.new()
        self.bm.from_mesh(self.ob.data)
        self.uv = self.bm.loops.layers.uv.active
        if self.uv is None:
            self.bm.free()
            raise RuntimeError(f"{self.cmd}: {self.ob.name} has no UVs")
        self.bm.faces.ensure_lookup_table()
        self.bm.edges.ensure_lookup_table()
        self.loops = [l for f in self.bm.faces for l in f.loops]
        return self

    def __exit__(self, exc_type, exc, tb):
        try:
            if exc_type is None:
                self.bm.to_mesh(self.ob.data)
                self.ob.data.update()
        finally:
            self.bm.free()


def _faces_of(cmd, args):
    """{object: [face ids] or None (= all)} from faces, edges, vertices or UVs (a face using any of them), meshes."""
    names = list(_flatten(args))
    if not names:
        return targets(cmd, args, "f")
    out = {}
    for n in names:
        m = _COMP.match(str(n))
        if m is None:
            out[_shim._object(n)] = None
            continue
        ob = _shim._object(m.group(1))
        if ob.type != 'MESH':
            raise RuntimeError(f"{cmd}: {ob.name} is not a polygon mesh")
        me, kind = ob.data, m.group(2)
        if kind == "f":
            ids = targets(cmd, [n], "f")[ob]
        elif kind == "map":
            pts = uv_points(me)
            uvs = _uv_targets(cmd, [n])[ob]
            loops = {li for i in (range(len(pts)) if uvs is None else uvs) for li in pts[i]}
            ids = [p.index for p in me.polygons if loops.intersection(p.loop_indices)]
        else:
            sel = targets(cmd, [n], kind)[ob]
            seq = me.vertices if kind == "vtx" else me.edges
            picked = set(range(len(seq)) if sel is None else sel)
            ids = [p.index for p in me.polygons
                   if picked.intersection(p.vertices if kind == "vtx" else
                                          [me.loops[li].edge_index for li in p.loop_indices])]
        if out.get(ob, []) is not None:
            out.setdefault(ob, []).extend(ids)
    return out


# --- polyMapDel -------------------------------------------------------------------------------------------------

def polyMapDel(*args, **kwargs):
    """``polyMapDel pCube1.f[0]`` = UV > Delete UVs: the faces (of the faces / edges / vertices / UVs named) lose
    their UVs; returns [polyMapDelN]."""
    from ..operators.uv_modify import mark_unmapped
    from ..operators.uv_shells import delete_uvs
    f = _Flags("polyMapDel", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMapDel", _CACHE)
    f.done()
    found = _faces_of("polyMapDel", args)
    if not found:
        raise RuntimeError("polyMapDel: no faces, edges or UVs given or selected")
    context = bpy.context
    _object_mode()
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            with _Bm(ob, "polyMapDel") as b:
                faces = list(b.bm.faces) if ids is None else [b.bm.faces[i] for i in sorted(set(ids))]
                keep = [fc.index for fc in faces]
                mark_unmapped(b.bm, b.uv, faces)
                b.bm.faces.ensure_lookup_table()
                delete_uvs([b.bm.faces[i] for i in keep], b.bm.loops.layers.uv.active)
            node = finish(context, ob, before, "polyMapDel", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


# --- polyMergeUV / polyMapSew ---------------------------------------------------------------------------------------

def polyMergeUV(*args, **kwargs):
    """``polyMergeUV pPlane1.map[*] -d 0.01`` = UV > Merge UVs: the named UVs of one vertex closer than -distance
    meet at their average (uv_shells.merge_points); returns [polyMergeUVN]."""
    from ..operators.uv_shells import merge_points
    f = _Flags("polyMergeUV", kwargs)
    d = float(f.get("distance", "d", 0.0))
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMergeUV", (("uvSetName", "uvs", None), *_CACHE))
    f.done()
    found = _uv_targets("polyMergeUV", args)
    if not found:
        raise RuntimeError("polyMergeUV: no UVs given or selected")
    context = bpy.context
    _object_mode()
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            pts = uv_points(ob.data)
            with _Bm(ob, "polyMergeUV") as b:
                merge_points([[b.loops[li] for li in pts[i]] for i in (range(len(pts)) if ids is None
                                                                       else sorted(set(ids)))], b.uv, d)
            node = finish(context, ob, before, "polyMergeUV", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


def polyMapSew(*args, **kwargs):
    """``polyMapSew pPlane1.e[12]`` = UV > Sew UV Edges: the UVs on each edge meet half-way, the seam goes
    (uv_tools.sew); returns [polyMapSewN]."""
    from ..operators import uv_tools
    f = _Flags("polyMapSew", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyMapSew", _CACHE)
    f.done()
    found = targets("polyMapSew", args, "e")
    if not found:
        raise RuntimeError("polyMapSew: no edges given or selected")
    context = bpy.context
    _object_mode()
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            with _Bm(ob, "polyMapSew") as b:
                edges = list(b.bm.edges) if ids is None else [b.bm.edges[i] for i in sorted(set(ids))]
                uv_tools.sew(b.bm, b.uv, edges)
            node = finish(context, ob, before, "polyMapSew", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


# --- polyContourProjection ----------------------------------------------------------------------------------------

def polyContourProjection(*args, **kwargs):
    """``polyContourProjection pPlane1.f[*]`` = UV > Contour Stretch on a rectangle of quads (``contour_grid``:
    each grid line spread over 0-1 by 3D length); other face sets go through the menu item (Follow Active Quads,
    stretched to 0-1). Returns [polyContourProjN]."""
    from ..operators import uv_modify
    from ..operators.uv_projection import contour_grid
    f = _Flags("polyContourProjection", kwargs)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyContourProjection", (("method", "m", None), ("smoothness0", "s0", None),
                                          ("smoothness1", "s1", None), ("smoothness2", "s2", None),
                                          ("smoothness3", "s3", None), ("offset0", "o0", None),
                                          ("offset1", "o1", None), ("offset2", "o2", None),
                                          ("offset3", "o3", None), ("flipRails", "fr", None),
                                          ("reduceShear", "rs", None), ("userDefinedCorners", "udc", None),
                                          ("insertBeforeDeformers", "ibd", None), ("createNewMap", "cm", False),
                                          ("uvSetName", "uvs", None), ("worldSpace", "ws", None), *_CACHE))
    f.done()
    found = targets("polyContourProjection", args, "f")
    if not found:
        raise RuntimeError("polyContourProjection: no mesh or faces given or selected")
    context = bpy.context
    _object_mode()
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            before = inputs(ob)
            uv_modify.ensure_projected(ob.data)
            with _Bm(ob, "polyContourProjection") as b:
                faces = [fc for fc in b.bm.faces if ids is None or fc.index in set(ids)]
                ok = contour_grid(faces, b.uv, ob.matrix_world)
                if ok:
                    uv_modify.mark_projected(b.bm, faces)
            if not ok:
                from .cmds_poly_ops2 import call, edit
                with edit(context, ob, "f", ids):
                    call("allset.uv_contour", "polyContourProjection")
            node = finish(context, ob, before, "polyContourProj", ch)
            if node is not None:
                out.append(node)
    _shim._select_only(list(found))
    return out


# --- polyForceUV -unitize -------------------------------------------------------------------------------------------

def polyForceUV(*args, **kwargs):
    """``polyForceUV pSphere1.f[*] -unitize`` = UV Editor > Modify > Unitize: each face on the 0-1 square
    (uv_modify.unitize); the UVs change in the polyTweakUVN node. Returns nothing like Maya."""
    from ..operators import uv_modify
    f = _Flags("polyForceUV", kwargs)
    uni = f.get("unitize", "uni", False)
    _ignored(f, "polyForceUV", (("unshare", "ush", False), ("normalize", "n", None), ("local", "l", None),
                                ("preserveAspectRatio", "pas", None), ("cameraProjection", "cp", False),
                                ("uvSetName", "uvs", None), ("numItems", "ni", None)))
    f.done()
    if not uni:
        raise RuntimeError("polyForceUV: only -unitize is supported")
    found = targets("polyForceUV", args, "f")
    if not found:
        raise RuntimeError("polyForceUV: no mesh or faces given or selected")
    context = bpy.context
    _object_mode()
    for ob, ids in found.items():
        before = inputs(ob)
        with _Bm(ob, "polyForceUV") as b:
            faces = list(b.bm.faces) if ids is None else [b.bm.faces[i] for i in sorted(set(ids))]
            uv_modify.unitize(b.bm, b.uv, faces)
        _tweak(context, ob, before)
    return None


# --- runtime commands on the selection: SplitUV, CreateUVShellAlongBorder -----------------------------------------------

def _on_selection(cmd, opid, keep_uvs=False):
    """Run UV menu operator ``opid`` on the meshes in Edit Mode (their current pick), leaving a polyMapCut node on
    each mesh it changed. ``keep_uvs``: the picked Maya UVs stay picked by id (Maya keeps map[12] picked after a
    split; the UVs split off it are new ids and not picked)."""
    from .. import compat
    from ..operators import uv_modify
    from .cmds_poly_ops2 import call
    context = bpy.context
    obs = [o for o in context.objects_in_mode_unique_data if o.type == 'MESH'] if context.mode == 'EDIT_MESH' else []
    if not obs:
        raise RuntimeError(f"{cmd}: select UVs, edges or faces of a mesh")
    before = {ob: inputs(ob) for ob in obs}
    picked = {}
    if keep_uvs:
        for ob in obs:
            bm = bmesh.from_edit_mesh(ob.data)
            uv = bm.loops.layers.uv.active
            if uv is not None:
                uv_modify._index_loops(bm)
                pts, _where = uv_modify.all_points(bm, uv)
                picked[ob] = [i for i, ls in enumerate(pts) if any(compat.uv_vert_selected(l, uv) for l in ls)]
    def uvs(ob):            # (a mesh in Edit Mode reads its UVs through BMesh only)
        bm = bmesh.from_edit_mesh(ob.data)
        uv = bm.loops.layers.uv.active
        return [] if uv is None else [tuple(l[uv].uv) for f in bm.faces for l in f.loops]

    stamp = {ob: uvs(ob) for ob in obs}
    call(opid, cmd)
    for ob in obs:
        if uvs(ob) == stamp[ob]:
            continue
        finish(context, ob, before[ob], "polyMapCut")
        if ob in picked:
            bm = bmesh.from_edit_mesh(ob.data)
            uv = bm.loops.layers.uv.active
            uv_modify._index_loops(bm)
            pts, _where = uv_modify.all_points(bm, uv)
            keep = {l for i in picked[ob] if i < len(pts) for l in pts[i]}
            for fc in bm.faces:
                for lp in fc.loops:
                    compat.set_uv_vert_selected(lp, uv, lp in keep)
            for fc in bm.faces:
                for lp in fc.loops:
                    compat.set_uv_edge_selected(lp, uv, compat.uv_vert_selected(lp, uv) and
                                                compat.uv_vert_selected(lp.link_loop_next, uv))
            bmesh.update_edit_mesh(ob.data)
    return None


def DeleteUVs():
    """Runtime command DeleteUVs = UV Editor > Edit > Delete: polyMapDel on the picked components; nothing stays
    selected (like Maya)."""
    out = polyMapDel()
    _shim.select(clear=True)
    return out


def SplitUV():
    """Runtime command SplitUV = UV > Split UVs on the picked UVs (each face around them gets its own UV); leaves a
    polyMapCut node, the picked UVs stay picked."""
    return _on_selection("SplitUV", "allset.uv_split", keep_uvs=True)


def CreateUVShellAlongBorder():
    """Runtime command CreateUVShellAlongBorder = UV Editor > Cut/Sew > Create UV Shell on the picked faces (cut
    along their border); leaves a polyMapCut node."""
    return _on_selection("CreateUVShellAlongBorder", "allset.uv_create_shell")


__all__ = ["polyMapDel", "polyMergeUV", "polyMapSew", "polyContourProjection", "polyForceUV", "DeleteUVs",
           "SplitUV", "CreateUVShellAlongBorder"]
