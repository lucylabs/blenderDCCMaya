# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike, the UV Editor's runtime commands (batch 10): each runs the kit's UV Editor menu operator on
the current selection (what the menu item does) and leaves Maya's history node:

- Modify: texGatherShells, DistributeShells, UVUnstackShells, UVStackSimilarShells, texLinearAlignUVs, AlignUV,
  MapUVBorder, texStraightenShell, texOrientEdge, MatchUVs, UVStraighten, DistributeUVs, LayoutUVAlong,
  polyRotateUVsByVertex (Cycle)
- Cut/Sew: StitchTogether; Modify: GridUV (Match Grid); Create: UVNormalBasedProjection
- Edit: CopyUVs, PasteUVs; Select: SelectUnmappedFaces, SelectUVBorderComponents
- UV Sets: polyCopyUV (Copy UVs to UV Set)

Like Maya, a runtime command the selection doesn't suit does nothing and raises no error (Maya prints a warning):
StitchTogether on edges that are no UV border, GridUV without selected UVs, Straighten Shell without an edge loop."""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags
from .cmds_poly_ops import _history, _ignored
from .cmds_poly_ops2 import finish, inputs
from .cmds_uv_ops import _CACHE, _tweak
from .cmds_uv_ops2 import _faces_of, _object_mode


def _edit_meshes():
    context = bpy.context
    if context.mode != 'EDIT_MESH':
        return []
    return [o for o in context.objects_in_mode_unique_data if o.type == 'MESH']


def _uv_stamp(ob):
    import bmesh
    bm = bmesh.from_edit_mesh(ob.data)
    uv = bm.loops.layers.uv.active
    return None if uv is None else [tuple(l[uv].uv) for f in bm.faces for l in f.loops]


def _run(cmd, opid, props=None, nodes=("polyTweakUV",), always=False, quiet=False):
    """Run UV Editor menu operator ``opid`` on the meshes in Edit Mode (their current pick). Each mesh whose UVs
    changed (every mesh when ``always`` and the operator ran) gets ``nodes`` in order: "polyTweakUV" reuses the
    newest node when it is a polyTweakUV (Maya's MEL procedures edit UVs with polyEditUV), "polyTweakUV+" is always a
    new one. ``quiet``: an operator that finds nothing to do is no error (Maya warns only)."""
    obs = _edit_meshes()
    if not obs:
        if quiet:
            print(f"# Warning: {cmd}: select UVs, edges or faces of a mesh")
            return None
        raise RuntimeError(f"{cmd}: select UVs, edges or faces of a mesh")
    context = bpy.context
    before = {ob: inputs(ob) for ob in obs}
    stamp = {ob: _uv_stamp(ob) for ob in obs}
    mod, name = opid.split(".")
    try:
        r = getattr(getattr(bpy.ops, mod), name)('EXEC_DEFAULT', **(props or {}))
    except RuntimeError as err:
        raise RuntimeError(f"{cmd}: {str(err).splitlines()[0].replace('Error: ', '')}") from None
    if 'FINISHED' not in r:
        if quiet:
            print(f"# Warning: {cmd}: nothing to do for this selection")
            return None
        raise RuntimeError(f"{cmd}: the kit's operator did not run ({', '.join(sorted(r))})")
    out = []
    for ob in obs:
        if not always and _uv_stamp(ob) == stamp[ob]:
            continue
        b = before[ob]
        for node in nodes:
            made = _tweak(context, ob, b) if node == "polyTweakUV" else finish(context, ob, b, node.rstrip("+"))
            b = inputs(ob)
            if made is not None and made not in out:
                out.append(made)
    return out or None


# --- Modify ---------------------------------------------------------------------------------------------------------

def texGatherShells():
    """UV Editor > Modify > Gather Shells: the selected shells outside 0-1 back into it by whole tiles."""
    return _run("texGatherShells", "allset.uv_gather_shells", quiet=True)


def DistributeShells():
    """UV Editor > Modify > Distribute Shells (default options: right, no padding)."""
    return _run("DistributeShells", "allset.uv_distribute")


def UVUnstackShells():
    """UV Editor > Modify > Unstack Shells: the selected shells moved apart so none overlap."""
    return _run("UVUnstackShells", "allset.uv_unstack", quiet=True)


def UVStackSimilarShells():
    """UV Editor > Modify > Stack Similar Shells (default tolerance)."""
    return _run("UVStackSimilarShells", "allset.uv_stack_similar", quiet=True)


def texLinearAlignUVs():
    """UV Editor > Modify > Linear Align: the selected UVs onto one line through their bounding-box centre."""
    return _run("texLinearAlignUVs", "allset.uv_linear_align", quiet=True)


def AlignUV():
    """UV Editor > Modify > Align (default options: U, min)."""
    return _run("AlignUV", "allset.uv_align_to", {"axis": 'U', "where": 'MIN'})


def MapUVBorder():
    """UV Editor > Modify > Map Border (default Square); a polyTweakUV node even when the border already was."""
    return _run("MapUVBorder", "allset.uv_map_border", always=True)


def texStraightenShell():
    """UV Editor > Modify > Straighten Shell: leaves Maya's polyOptUvs node; without a straight-able UV edge loop
    in the selection the UVs stay."""
    obs = _edit_meshes()
    out = _run("texStraightenShell", "allset.uv_straighten_shell", nodes=("polyOptUvs",), quiet=True)
    if out is None:             # nothing straightened: Maya still leaves its (no-op) polyOptUvs node
        out = [n for n in (finish(bpy.context, ob, inputs(ob), "polyOptUvs") for ob in obs) if n]
    return out or None


def texOrientEdge():
    """UV Editor > Modify > Orient Shells to Edges: each shell turned so its selected edge lies along U or V."""
    return _run("texOrientEdge", "allset.uv_orient_edges", quiet=True)


def MatchUVs():
    """UV Editor > Modify > Match UVs (default tolerance 0.01): close selected UVs meet."""
    return _run("MatchUVs", "uv.remove_doubles", {"threshold": 0.01})


def UVStraighten():
    """UV Editor > Modify > Straighten UVs (default options)."""
    return _run("UVStraighten", "allset.uv_straighten_uvs", quiet=True)


def DistributeUVs():
    """UV Editor > Modify > Distribute UVs (default options: U, automatic distance)."""
    return _run("DistributeUVs", "allset.uv_distribute_uvs", quiet=True)


def LayoutUVAlong():
    """UV Editor > Modify > Layout Along (default options: U); a polyLayoutUV node like Maya."""
    return _run("LayoutUVAlong", "allset.uv_layout_along", nodes=("polyLayoutUV",), quiet=True)


def polyRotateUVsByVertex():
    """UV Editor > Modify > Cycle: the UVs of the selected face one corner on; the face is cut from its shell first
    (polyMapCut, then polyTweakUV, like Maya)."""
    return _run("polyRotateUVsByVertex", "allset.uv_cycle", nodes=("polyMapCut", "polyTweakUV+"))


# --- Cut/Sew, Create -------------------------------------------------------------------------------------------------

def StitchTogether():
    """UV Editor > Cut/Sew > Stitch Together on the selected border edges / UVs."""
    return _run("StitchTogether", "allset.uv_stitch_together", nodes=("polyMapSewMove",), quiet=True)


def GridUV():
    """GridUV = UV Editor > Modify > Match Grid (GUI Maya, default options: 256 map, pixel centres): each UV of
    the selected faces / UVs to its grid cell centre; a new polyTweakUV."""
    return _run("GridUV", "allset.uv_match_grid", nodes=("polyTweakUV+",), quiet=True)


def UVNormalBasedProjection():
    """UV Editor > Create > Normal-based: a planar projection of the selected faces along their mean normal, then
    Maya's polyLayoutUV (GUI Maya leaves both nodes)."""
    return _run("UVNormalBasedProjection", "allset.uv_planar", nodes=("polyPlanarProj", "polyLayoutUV"))


# --- Edit ------------------------------------------------------------------------------------------------------------

def CopyUVs():
    """UV Editor > Edit > Copy: the selected faces' UVs (else the selected UVs) to the UV clipboard."""
    if not _edit_meshes():
        raise RuntimeError("CopyUVs: select faces or UVs")
    r = bpy.ops.allset.uv_copy_uvs('EXEC_DEFAULT')
    if 'FINISHED' not in r:
        print("# Warning: CopyUVs: nothing selected to copy")
    return None


def PasteUVs():
    """UV Editor > Edit > Paste: the copied UVs onto the selected faces (their own new UVs); a new polyTweakUV."""
    return _run("PasteUVs", "allset.uv_paste_uvs", nodes=("polyTweakUV+",), quiet=True)


# --- Select ----------------------------------------------------------------------------------------------------------

def _select_op(path):
    from ..ui import menu_map
    item = menu_map.MAP[path]
    opid, props = (item, {}) if isinstance(item, str) else (item[0], dict(item[1]))
    if bpy.context.mode == 'OBJECT' and any(o.type == 'MESH' for o in _shim._selection()):
        bpy.ops.object.mode_set(mode='EDIT')     # the UV Editor shows the selected meshes' UVs
    mod, name = opid.split(".")
    getattr(getattr(bpy.ops, mod), name)('EXEC_DEFAULT', **props)
    return None


def SelectUnmappedFaces():
    """UV Editor > Select > Unmapped Faces: the faces without UVs of the selected meshes."""
    return _select_op("UV Editor/Select/Unmapped Faces")


def SelectUVBorderComponents():
    """UV Editor > Select > Texture Borders."""
    return _select_op("UV Editor/Select/Texture Borders")


# --- UV Sets ---------------------------------------------------------------------------------------------------------

def polyCopyUV(*args, **kwargs):
    """``polyCopyUV pCube1.f[*] -uvSetNameInput uvSet1 -uvSetName map1`` = UV Sets > Copy UVs to UV Set: the faces'
    UVs of one UV set (default: the current one) into another (default: the current one; -createNewMap makes it when
    missing); returns [polyCopyUVN]."""
    f = _Flags("polyCopyUV", kwargs)
    src_name = f.get("uvSetNameInput", "uvi")
    dst_name = f.get("uvSetName", "uvs")
    create = f.get("createNewMap", "cm", False)
    ch = f.get("constructionHistory", "ch", True)
    _ignored(f, "polyCopyUV", _CACHE)
    f.done()
    found = _faces_of("polyCopyUV", args)
    if not found:
        raise RuntimeError("polyCopyUV: no faces or meshes given or selected")
    context = bpy.context
    _object_mode()
    out = []
    with _history(context, ch):
        for ob, ids in found.items():
            me = ob.data
            layers = me.uv_layers
            src = layers.get(src_name) if src_name else layers.active
            if src is None:
                raise RuntimeError(f"polyCopyUV: {ob.name} has no UV set {src_name or ''}".rstrip())
            dst = layers.get(dst_name) if dst_name else layers.active
            if dst is None:
                if not create:
                    raise RuntimeError(f"polyCopyUV: {ob.name} has no UV set {dst_name}")
                dst = layers.new(name=dst_name)
                src = layers.get(src.name)
            before = inputs(ob)
            if dst.name != src.name:
                polys = me.polygons if ids is None else [me.polygons[i] for i in sorted(set(ids))]
                for p in polys:
                    for li in p.loop_indices:
                        dst.data[li].uv = src.data[li].uv
                me.update()
            node = finish(context, ob, before, "polyCopyUV", ch)
            if node is not None:
                out.append(node)
    return out


# MEL procedures of these menu items (the others are runtime commands): maya.mel.eval runs them bare too
MEL_PROCS = ("texGatherShells", "texLinearAlignUVs", "texStraightenShell", "texOrientEdge", "polyRotateUVsByVertex")

__all__ = ["texGatherShells", "DistributeShells", "UVUnstackShells", "UVStackSimilarShells", "texLinearAlignUVs",
           "AlignUV", "MapUVBorder", "texStraightenShell", "texOrientEdge", "MatchUVs", "UVStraighten", "DistributeUVs",
           "LayoutUVAlong", "polyRotateUVsByVertex", "StitchTogether",
           "GridUV", "UVNormalBasedProjection", "CopyUVs", "PasteUVs", "SelectUnmappedFaces",
           "SelectUVBorderComponents", "polyCopyUV"]
