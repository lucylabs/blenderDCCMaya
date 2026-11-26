# SPDX-License-Identifier: GPL-3.0-or-later
"""UV projections: Maya UV > Automatic (``auto_project``: plane choice, shells and their packed layout, with
operators/autoproj_layout.py; ``allset.uv_automatic``) and its editable polyAutoProj node (the ``AUTOPROJ`` spec of
operators/extrude_spec.py, ``allset.uv_automatic_edit``), and UV > Contour Stretch (``allset.uv_contour``: Follow Active
Quads, then 0-1) and UV > Cylindrical / Spherical (``allset.uv_cylindrical`` / ``allset.uv_spherical``,
``round_project``). From object mode they act on every face of the selected meshes (``_ObjectFaces``).
"""

import math

import bmesh
import bpy
from bpy.props import EnumProperty, FloatProperty, IntProperty, StringProperty
from mathutils import Vector

from .. import undo_steps
from . import units
from .uv_islands import _with_faces


# --- Automatic / Contour Stretch -------------------

def _maya_shells(faces, k_unit, optimize=True, planes=6):
    """Maya's own plane choice and shells (autoproj_layout.assign_planes, with Fewer pieces on) for one of
    the plane counts in ``autoproj_layout.PLANE_SETS``, fed with the faces in index order and the points in Maya
    axes and units (Blender (x, y, z) = Maya (x, -z, y)). Returns ``[(projector, faces)]``; a projector maps a Blender point to the plane's (u, v)."""
    from . import autoproj_layout
    faces = sorted(faces, key=lambda f: f.index)
    ids = {}
    for f in faces:
        for v in f.verts:
            ids.setdefault(v, len(ids))
    points = [(v.co.x * k_unit, v.co.z * k_unit, -v.co.y * k_unit) for v in ids]
    shells = autoproj_layout.assign_planes(points, [[ids[v] for v in f.verts] for f in faces], optimize=optimize,
                                           planes=planes)
    pset = autoproj_layout.PLANE_SETS[planes]
    normals = autoproj_layout.face_normals(points, [[ids[v] for v in f.verts] for f in faces]) \
        if pset.both_sides else None
    out = []
    for plane, group in shells:
        n, mu, mv = pset.frames[plane]
        if normals is not None:
            # a plane that takes faces on both sides (3 planes) projects the faces behind it from behind: the frame
            # of the opposite plane, so their U is not mirrored (Maya)
            side = sum(float(normals[i][0]) * n[0] + float(normals[i][1]) * n[1] + float(normals[i][2]) * n[2]
                       for i in group)
            if side < 0:
                _n, mu, mv = autoproj_layout.plane_frame((-n[0], -n[1], -n[2]))
        # Maya (x, y, z) of a Blender point = (x, z, -y): the frame vectors in Blender axes
        u = Vector((mu[0], -mu[2], mu[1])) * k_unit
        v = Vector((mv[0], -mv[2], mv[1])) * k_unit
        out.append(((lambda co, u=u, v=v: (co.dot(u), co.dot(v))), [faces[i] for i in group], plane))
    return out


def _with_projected_attr(obs):
    from .uv_modify import ensure_projected
    for ob in obs:
        ensure_projected(ob.data)
    return obs


def _mark_projected(bm, faces):
    from .uv_modify import mark_projected       # Maya numbers projected UVs anew (Maya UV ids, uv_modify.all_points)
    mark_projected(bm, faces)


def auto_project(bm, uv, faces, planes=6, spacing=0.2, unit=1.0, optimize=True):
    """Maya's UV > Automatic on ``faces`` (object space) with its start options: faces take their planes
    and form shells Maya's way for every Planes choice (``_maya_shells``: candidate planes within the plane count's
    angle, seeds by fewest candidates, flood fill that stops where a shell would overlap itself). Shells are laid out
    in 0-1 at one scale with ``spacing`` percent between them by Maya's packed "Into square"
    layout (operators/autoproj_layout.py). ``unit`` = Blender length of one Maya unit
    (``units.maya_unit``): Maya projects and packs in Maya units. Returns the shell count."""
    from . import autoproj_layout
    faces = [f for f in faces if not f.hide]
    k_unit = 1.0 / (unit or 1.0)
    planes = int(planes) if int(planes) in autoproj_layout.PLANE_SETS else 6
    shells = _maya_shells(faces, k_unit, optimize, planes)
    made = [group for _proj, group, _plane in shells]          # Maya's creation order, faces in flood-fill order
    # Maya's shell order for the layout = ascending lowest face index
    shells.sort(key=lambda s: min(f.index for f in s[1]))
    flat = [{lp: proj(lp.vert.co) for g in group for lp in g.loops} for proj, group, _plane in shells]
    if not flat:
        return 0
    lay = autoproj_layout.layout([autoproj_layout.bbox_of(pts.values()) for pts in flat], max(0.0, spacing))
    for i, pts in enumerate(flat):
        for lp, (x, y) in pts.items():
            lp[uv].uv = lay.transform(i, x, y)
    _mark_projected(bm, faces)
    # Maya numbers the new UVs shell by shell in the order it made them, each shell's faces in its flood-fill order
    # (from the face that seeded it), face corner by face corner: a rank per face (uv_modify.maya_order)
    from .uv_modify import mark_projected
    rank = 1
    for group in made:
        for f in group:
            mark_projected(bm, [f], rank)
            rank += 1
    return len(flat)


def fit_unit(loops, uv):
    """Stretch the UVs of ``loops`` to fill 0-1 (Maya Contour Stretch: a strip of faces fills the square)."""
    pts = [lp[uv].uv.copy() for lp in loops]
    if not pts:
        return
    x0, y0 = min(p.x for p in pts), min(p.y for p in pts)
    w = (max(p.x for p in pts) - x0) or 1.0
    h = (max(p.y for p in pts) - y0) or 1.0
    for lp, p in zip(loops, pts):
        lp[uv].uv = ((p.x - x0) / w, (p.y - y0) / h)


class _ObjectFaces:
    """From object mode: the selected meshes in edit mode with every face selected (Maya converts an object selection
    to its faces for UV projections), back to
    object mode afterwards. In edit mode: nothing."""

    def __init__(self, context):
        self.context = context
        self.entered = False

    def __enter__(self):
        return _with_projected_attr(self._enter())

    def _enter(self):
        context = self.context
        if context.mode == 'EDIT_MESH':
            return [o for o in context.objects_in_mode_unique_data if o.type == 'MESH']
        meshes = [o for o in context.selected_objects if o.type == 'MESH']
        if not meshes:
            return []
        if context.view_layer.objects.active not in meshes:
            context.view_layer.objects.active = meshes[0]
        bpy.ops.object.mode_set(mode='EDIT')
        self.entered = True
        bpy.ops.mesh.select_mode(type='FACE')
        bpy.ops.mesh.select_all(action='SELECT')
        return [o for o in bpy.context.objects_in_mode_unique_data if o.type == 'MESH']

    def __exit__(self, *exc):
        if self.entered:
            bpy.ops.object.mode_set(mode='OBJECT')
        return False


def _mesh_poll(context):
    if context.mode == 'EDIT_MESH':
        return True
    return context.mode == 'OBJECT' and any(o.type == 'MESH' for o in context.selected_objects)


PLANE_ITEMS = [(n, n, f"{n} projection planes") for n in ("3", "4", "5", "6", "8", "12")]


def new_uv_set(context, name):
    """Maya's Create new UV set of the projection windows: every mesh the projection works on (the meshes in edit
    mode, else the selected meshes) gets a new UV map called ``name`` (a free name: Blender's .001 suffix when
    taken), which becomes the current one, so the projection writes into it. Returns the new maps' names."""
    if not name:
        return []
    edit = context.mode == 'EDIT_MESH'
    obs = [o for o in (context.objects_in_mode_unique_data if edit else context.selected_objects) if o.type == 'MESH']
    if not obs:
        return []
    if edit:
        bpy.ops.object.mode_set(mode='OBJECT')
    made = []
    try:
        done = set()
        for ob in obs:
            if ob.data in done:
                continue
            done.add(ob.data)
            layer = ob.data.uv_layers.new(name=name, do_init=False)
            if layer is not None:
                ob.data.uv_layers.active = layer
                made.append(layer.name)
    finally:
        if edit:
            bpy.ops.object.mode_set(mode='EDIT')
    return made


class ALLSET_OT_uv_automatic(bpy.types.Operator):
    """Project UVs from several planes at once (Maya UV > Automatic): the selected faces, or every face of the
    selected meshes in object mode"""
    bl_idname = "allset.uv_automatic"
    bl_label = "Automatic"
    bl_options = {'REGISTER', 'UNDO'}

    planes: EnumProperty(name="Planes", items=PLANE_ITEMS, default="6")
    spacing: FloatProperty(name="Percentage Space", default=0.2, min=0.0, max=5.0)
    optimize: EnumProperty(name="Optimize For", items=(('FEWER', "Fewer pieces", "Fewer, larger shells"),
                                                       ('LESS', "Less distortion", "Every face on its best plane")),
                           default='FEWER', options={'SKIP_SAVE'})
    new_uv_set: StringProperty(name="New UV Set", options={'SKIP_SAVE'},
                               description="Project into a new UV map of this name (Maya: Create new UV set)")

    poll = classmethod(lambda cls, context: _mesh_poll(context))

    def execute(self, context):
        n = 0
        from . import extrude
        unit = units.maya_unit(context.scene)
        params = dict(AUTOPROJ.defaults, planes=int(self.planes), percentage_space=self.spacing,
                      optimize=1.0 if self.optimize == 'FEWER' else 0.0)
        new_uv_set(context, self.new_uv_set)
        made = []
        object_mode = context.mode == 'OBJECT'
        with _ObjectFaces(context) as obs:
            for ob in obs:
                bm = bmesh.from_edit_mesh(ob.data)
                if not any(f.select and not f.hide for f in bm.faces):
                    continue
                # the polyAutoProj history node (#150): Channel Box INPUTS / AE, editable values
                if extrude.record_new(context, ob, bm, AUTOPROJ, params, unit) is not None:
                    n += 1
                    made.append(ob)
        if object_mode:
            for ob in made:
                note_object_state(ob)
        if not n:
            self.report({'WARNING'}, "Select faces (or a mesh) to project.")
            return {'CANCELLED'}
        return {'FINISHED'}


# --- polyAutoProj history node (Issue #150) ------------------------------------------------
# Maya's UV > Automatic leaves a polyAutoProj node whose Channel Box INPUTS rows can be edited
# (Planes, Optimize, Layout, Percentage Space, Scale Mode, Layout Method
# after the projection's Translate / Rotate / Scale / Pivot). The kit's node shows the rows it rebuilds with
# (Planes, Optimize = 1 Fewer pieces / 0 Less distortion, Percentage Space); the others stay at their
# defaults (Into square, Uniform, Bounding box, no projection transform). Like the kit's extrude / bevel
# nodes it is the last kit operation on the mesh (operators/extrude_record.py records); a UV > Automatic run from object
# mode stays editable there while the mesh's UVs are the ones it made.

PLANE_COUNTS = (3, 4, 5, 6, 8, 12)


def _build_autoproj(bm, params, unit):
    faces = [f for f in bm.faces if f.select and not f.hide]
    if not faces:
        return []
    planes = min(PLANE_COUNTS, key=lambda n: abs(n - int(round(params["planes"]))))
    uv = bm.loops.layers.uv.verify()
    auto_project(bm, uv, faces, planes, max(0.0, params["percentage_space"]), unit,
                 optimize=int(round(params["optimize"])) >= 1)
    return list({v for f in faces for v in f.verts})


def _uv_state(me):
    import numpy as np
    layer = me.uv_layers.active
    if layer is None:
        return None
    a = np.empty(len(layer.data) * 2, dtype=np.float32)
    layer.data.foreach_get("uv", a)
    return (len(me.vertices), len(me.polygons), layer.name, hash(a.tobytes()))


def note_object_state(ob):
    """Remember the UVs a UV > Automatic (or Planar) left on ``ob`` (object mode): its node stays while they are unchanged."""
    from . import extrude
    rec = extrude.RECORDS.get(ob.name)
    if rec is not None and rec.spec in (AUTOPROJ, PLANARPROJ):
        rec.object_state = _uv_state(ob.data)


def object_state_ok(ob, rec):
    st = getattr(rec, "object_state", None)
    if st is not None and st == _uv_state(ob.data):
        return True
    # made (or last changed) in edit mode: after Tab out the mesh equals a state the node stored (its whole-mesh hash
    # includes the UVs), so the node stays like Maya's; remember these UVs for the cheap check
    from .extrude_record import mesh_state_ok
    if mesh_state_ok(ob, rec):
        rec.object_state = _uv_state(ob.data)
        return True
    return False


def _autoproj_spec():
    from . import extrude
    return extrude.add_spec(extrude.Spec(
        'AUTOPROJ', "polyAutoProj", ("planes", "optimize", "percentage_space"),
        {"planes": "Planes", "optimize": "Optimize", "percentage_space": "Percentage Space"},
        {"planes": 6, "optimize": 1.0, "percentage_space": 0.2},
        {"planes": "INT", "optimize": "NONE", "percentage_space": "NONE"},
        None, "uv_automatic_edit", _build_autoproj, in_view=False, object_check=object_state_ok,
        object_note=note_object_state, pre_uv=True))


AUTOPROJ = _autoproj_spec()


def _edit_node(context, spec, params):
    """Rebuild the active object's last ``spec`` node with ``params`` (edit mode: every object in it whose last node
    it is; object mode: the active object while its mesh is still the node's result)."""
    from . import extrude
    unit = units.maya_unit(context.scene)
    if context.mode == 'EDIT_MESH':
        done = 0
        for ob in context.objects_in_mode_unique_data:
            rec = extrude.RECORDS.get(ob.name)
            if rec is not None and rec.spec is spec and rec.pre is not None and (
                    rec.live or extrude.current(ob) is not None):
                done += bool(extrude.run(ob, rec, params, unit))
        return {'FINISHED'} if done else {'CANCELLED'}
    ob = context.active_object
    rec = extrude.object_record(ob)
    if rec is None or rec.spec is not spec:
        return {'CANCELLED'}
    sel = list(context.selected_objects)
    for o in sel:
        o.select_set(o == ob)
    bpy.ops.object.mode_set(mode='EDIT')
    try:
        ok = extrude.run(ob, rec, params, unit)
    finally:
        bpy.ops.object.mode_set(mode='OBJECT')
        for o in sel:
            o.select_set(True)
    note_object_state(ob)
    return {'FINISHED'} if ok else {'CANCELLED'}


@undo_steps.no_redo_panel      # no Adjust Last Operation (Maya has none)
class ALLSET_OT_uv_automatic_edit(bpy.types.Operator):
    """Change the last UV > Automatic (Maya: edit the polyAutoProj node). Blender keeps no history, so only the
    last one can be changed"""
    bl_idname = "allset.uv_automatic_edit"
    bl_label = "polyAutoProj"
    bl_options = {'REGISTER', 'UNDO'}

    planes: IntProperty(name="Planes", default=6, min=3, max=12, options={'SKIP_SAVE'})
    optimize: FloatProperty(name="Optimize", default=1.0, min=0.0, max=1.0, options={'SKIP_SAVE'},
                            description="1 = Fewer pieces, 0 = Less distortion")
    percentage_space: FloatProperty(name="Percentage Space", default=0.2, min=0.0, max=5.0, options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.mode in {'EDIT_MESH', 'OBJECT'}

    def execute(self, context):
        params = {"planes": self.planes, "optimize": self.optimize, "percentage_space": self.percentage_space}
        return _edit_node(context, AUTOPROJ, params)


# --- polyPlanarProj history node (Issues #439 / #440) -------------------------------------------------------
# Maya's UV > Planar (polyPlanarProjection, "Fit to bounding box", "Keep image width/height ratio" off) leaves a
# polyPlanarProj node: the projection's Width / Height (the selection's bounding box seen along the axis, Maya units)
# span 0-1, so the box fills the tile; its Image Center / Image Scale / Rotation Angle move the UVs in the tile. The
# kit's node has those rows (the projection centre stays on the selection's bounding box, no projection rotate);
# ``axis`` (no row) is the direction it was made with: 0 the faces' own plane, 1 / 2 / 3 the scene's X / Y / Z.

PLANAR_AXES = ('NORMAL', 'X', 'Y', 'Z')
PLANAR_FIELDS = ("projection_width", "projection_height", "image_center_x", "image_center_y", "rotation_angle",
                 "image_scale_u", "image_scale_v")


def _planar_normal(axis_code):
    from .menu_extras import AXIS_NORMALS
    axis = PLANAR_AXES[max(0, min(3, int(round(axis_code))))]
    return AXIS_NORMALS.get(axis)


def planar_params(ob, faces, axis, unit, keep_ratio=None):
    """The new polyPlanarProj node's values for ``faces`` of ``ob`` projected along ``axis`` (PLANAR_AXES);
    ``keep_ratio`` (Maya Keep image width/height ratio): an equal projection width and height (None: only for the
    faces' own plane)."""
    from .menu_extras import faces_extent
    code = PLANAR_AXES.index(axis) if axis in PLANAR_AXES else 0
    w, h = faces_extent(ob, faces, _planar_normal(code), keep_ratio)
    k = 1.0 / (unit or 1.0)
    return dict(PLANARPROJ.defaults, projection_width=w * k, projection_height=h * k, axis=code)


def _build_planar(bm, params, unit, ob=None):
    from .menu_extras import project_faces
    faces = [f for f in bm.faces if f.select and not f.hide]
    if not faces or ob is None:
        return []
    layer = bm.loops.layers.uv.active or bm.loops.layers.uv.new("UVMap")
    unit = unit or 1.0
    project_faces(ob, faces, layer, _planar_normal(params["axis"]),
                  width=params["projection_width"] * unit, height=params["projection_height"] * unit,
                  image=(params["image_center_x"], params["image_center_y"], params["image_scale_u"],
                         params["image_scale_v"], params["rotation_angle"]))
    _mark_projected(bm, faces)
    return list({v for f in faces for v in f.verts})


def _planarproj_spec():
    from . import extrude
    labels = {"projection_width": "Projection Width", "projection_height": "Projection Height",
              "image_center_x": "Image Center X", "image_center_y": "Image Center Y",
              "rotation_angle": "Rotation Angle", "image_scale_u": "Image Scale U", "image_scale_v": "Image Scale V"}
    return extrude.add_spec(extrude.Spec(
        'PLANARPROJ', "polyPlanarProj", PLANAR_FIELDS, labels,
        {"projection_width": 1.0, "projection_height": 1.0, "image_center_x": 0.5, "image_center_y": 0.5,
         "rotation_angle": 0.0, "image_scale_u": 1.0, "image_scale_v": 1.0, "axis": 0},
        {f: "NONE" for f in PLANAR_FIELDS}, None, "uv_planar_edit", _build_planar, in_view=False,
        object_check=object_state_ok, object_note=note_object_state, pre_uv=True, hidden=("axis",),
        with_object=True))


PLANARPROJ = _planarproj_spec()


@undo_steps.no_redo_panel      # no Adjust Last Operation (Maya has none)
class ALLSET_OT_uv_planar_edit(bpy.types.Operator):
    """Change the last UV > Planar (Maya: edit the polyPlanarProj node). Blender keeps no history, so only the
    last one can be changed"""
    bl_idname = "allset.uv_planar_edit"
    bl_label = "polyPlanarProj"
    bl_options = {'REGISTER', 'UNDO'}

    projection_width: FloatProperty(name="Projection Width", default=1.0, options={'SKIP_SAVE'})
    projection_height: FloatProperty(name="Projection Height", default=1.0, options={'SKIP_SAVE'})
    image_center_x: FloatProperty(name="Image Center X", default=0.5, options={'SKIP_SAVE'})
    image_center_y: FloatProperty(name="Image Center Y", default=0.5, options={'SKIP_SAVE'})
    rotation_angle: FloatProperty(name="Rotation Angle", default=0.0, options={'SKIP_SAVE'})
    image_scale_u: FloatProperty(name="Image Scale U", default=1.0, options={'SKIP_SAVE'})
    image_scale_v: FloatProperty(name="Image Scale V", default=1.0, options={'SKIP_SAVE'})
    axis: IntProperty(name="Axis", default=0, min=0, max=3, options={'SKIP_SAVE', 'HIDDEN'})

    @classmethod
    def poll(cls, context):
        return context.mode in {'EDIT_MESH', 'OBJECT'}

    def execute(self, context):
        params = {f: getattr(self, f) for f in PLANAR_FIELDS + ("axis",)}
        return _edit_node(context, PLANARPROJ, params)


# --- Cylindrical / Spherical (Issue #442) ------------------------------------------------------------
# Like Maya's UV > Cylindrical / Spherical: the projection sits on the centre of the selection's world bounding box,
# its axis is the scene's up axis and the 3D View's angle plays no part. Around the axis a half turn spans one UV
# tile (the projection's horizontal sweep), the front (Maya +Z = Blender -Y) in the middle of the tile. Cylindrical
# spans the tile's height over the selection's height; Spherical spans one tile over a quarter turn up or down (its
# vertical sweep), the equator in the middle.

HORIZONTAL_SWEEP = math.pi
VERTICAL_SWEEP = math.pi / 2


def round_project(faces, uv, matrix, spherical=False):
    """Cylindrical (or Spherical) UVs on ``faces`` from the world bounding box of their vertices. A face keeps its
    corners within half a turn of its own centre, so faces across the back seam stay whole."""
    faces = [f for f in faces if not f.hide]
    pts = {v: matrix @ v.co for f in faces for v in f.verts}
    if not pts:
        return 0
    lo = Vector([min(p[i] for p in pts.values()) for i in range(3)])
    hi = Vector([max(p[i] for p in pts.values()) for i in range(3)])
    c = (lo + hi) / 2
    height = hi.z - lo.z
    tiny = max((hi - lo).length, 1e-9) * 1e-6

    def angle(p):
        return math.atan2(p.x - c.x, c.y - p.y)       # 0 at the front, a quarter turn at +X

    for f in faces:
        corners = [pts[v] for v in f.verts]
        ref = angle(sum(corners, Vector()) / len(corners))
        for lp in f.loops:
            p = pts[lp.vert]
            r = math.hypot(p.x - c.x, p.y - c.y)
            phi = angle(p) if r > tiny else ref           # a point on the axis takes its face's angle
            phi += 2 * math.pi * math.floor((ref + math.pi - phi) / (2 * math.pi))
            if spherical:
                v = 0.5 + math.atan2(p.z - c.z, r) / VERTICAL_SWEEP
            else:
                v = 0.5 + (p.z - c.z) / height if height > tiny else 0.5
            lp[uv].uv = (0.5 + phi / HORIZONTAL_SWEEP, v)
    return len(faces)


class _RoundProjection:
    bl_options = {'REGISTER', 'UNDO'}
    spherical = False

    new_uv_set: StringProperty(name="New UV Set", options={'SKIP_SAVE'},
                               description="Project into a new UV map of this name (Maya: Create new UV set)")

    poll = classmethod(lambda cls, context: _mesh_poll(context))

    def execute(self, context):
        done = 0
        new_uv_set(context, self.new_uv_set)
        with _ObjectFaces(context) as obs:
            for ob in obs:
                bm = bmesh.from_edit_mesh(ob.data)
                faces = [f for f in bm.faces if f.select and not f.hide]
                if not faces:
                    continue
                uv = bm.loops.layers.uv.verify()
                done += bool(round_project(faces, uv, ob.matrix_world, self.spherical))
                _mark_projected(bm, faces)
                bmesh.update_edit_mesh(ob.data)
        if not done:
            self.report({'WARNING'}, "Select faces (or a mesh) to project.")
            return {'CANCELLED'}
        return {'FINISHED'}


class ALLSET_OT_uv_cylindrical(_RoundProjection, bpy.types.Operator):
    """Project UVs from a cylinder around the scene's up axis, centred on the selection (Maya UV > Cylindrical):
    the selected faces, or every face of the selected meshes in object mode"""
    bl_idname = "allset.uv_cylindrical"
    bl_label = "Cylindrical"


class ALLSET_OT_uv_spherical(_RoundProjection, bpy.types.Operator):
    """Project UVs from a sphere around the scene's up axis, centred on the selection (Maya UV > Spherical):
    the selected faces, or every face of the selected meshes in object mode"""
    bl_idname = "allset.uv_spherical"
    bl_label = "Spherical"
    spherical = True


def _grid_coords(faces):
    """{vertex: (i, j)} of quads ``faces`` that form one rectangle of quads, else None. The first face's first corner
    is (0, 0); its edge to the next corner runs along j, its edge to the last corner along i."""
    fs = set(faces)
    if not faces or any(len(f.verts) != 4 for f in faces):
        return None
    start = faces[0]
    vs = [l.vert for l in start.loops]
    at = {vs[0]: (0, 0), vs[1]: (0, 1), vs[2]: (1, 1), vs[3]: (1, 0)}
    todo, seen = [start], {start}
    while todo:
        f = todo.pop()
        ring = [l.vert for l in f.loops]
        for k in range(4):
            a, b = ring[k], ring[(k + 1) % 4]
            d, c = ring[k - 1], ring[(k + 2) % 4]          # a's and b's other neighbours in f
            e = f.loops[k].edge
            for g in e.link_faces:
                if g is f or g not in fs or g in seen:
                    continue
                gr = [l.vert for l in g.loops]
                ia, ib = gr.index(a), gr.index(b)
                a2 = gr[ia - 1] if gr[ia - 1] is not b else gr[(ia + 1) % 4]
                b2 = gr[ib - 1] if gr[ib - 1] is not a else gr[(ib + 1) % 4]
                for v, base, opp in ((a2, a, d), (b2, b, c)):
                    p = (2 * at[base][0] - at[opp][0], 2 * at[base][1] - at[opp][1])
                    if at.setdefault(v, p) != p:
                        return None
                seen.add(g)
                todo.append(g)
    if len(seen) != len(fs) or len(set(at.values())) != len(at):
        return None
    i0 = min(p[0] for p in at.values())
    j0 = min(p[1] for p in at.values())
    at = {v: (p[0] - i0, p[1] - j0) for v, p in at.items()}
    ni = max(p[0] for p in at.values())
    nj = max(p[1] for p in at.values())
    if len(at) != (ni + 1) * (nj + 1) or len(fs) != ni * nj:
        return None
    return at


CONTOUR_CAP = 1.5     # Contour Stretch: a grid segment counts at most this x its neighbour lines' segment


def contour_grid(faces, uv, matrix):
    """Maya Contour Stretch on quads that form one rectangle of quads: U runs along the first face's edge from its
    first to its last corner, V down its first edge; each grid line spreads its UVs by 3D length over 0-1 (the
    first corner at (0, 1)); a segment counts at most 1.5 x the same segment of the neighbouring lines (Maya; the raised
    vertex itself of an off-centre one-point bump keeps Maya's plain-length place, probes/p57 v6: not modelled).
    Returns False (nothing changed) when the faces are not such a rectangle."""
    at = _grid_coords(faces)
    if at is None:
        return False
    grid = {p: v for v, p in at.items()}
    ni = max(p[0] for p in grid)
    nj = max(p[1] for p in grid)

    def seg_lengths(lines):
        """3D segment lengths of each grid line, each capped at 1.5 x the longest of the same segment on the
        neighbouring lines (Maya: a bump in one line counts at most 1.5 x its flat neighbours, probes/p48, p57; a
        ridge raised along every line keeps its full length; a sideways move is not capped)."""
        raw = []
        for line in lines:
            pts = [matrix @ x.co for x in line]
            raw.append([(b - a).length for a, b in zip(pts, pts[1:])])
        out = []
        for k, segs in enumerate(raw):
            near = [raw[m] for m in (k - 1, k + 1) if 0 <= m < len(raw)]
            out.append([min(seg, CONTOUR_CAP * max(n[i] for n in near)) if near else seg
                        for i, seg in enumerate(segs)])
        return out

    def spread(segs):
        acc = [0.0]
        for seg in segs:
            acc.append(acc[-1] + seg)
        return [t / acc[-1] if acc[-1] > 1e-12 else k / max(len(acc) - 1, 1) for k, t in enumerate(acc)]

    u, v = {}, {}
    rows = [[grid[(i, j)] for i in range(ni + 1)] for j in range(nj + 1)]
    for line, segs in zip(rows, seg_lengths(rows)):
        for vert, t in zip(line, spread(segs)):
            u[vert] = t
    cols = [[grid[(i, j)] for j in range(nj + 1)] for i in range(ni + 1)]
    for line, segs in zip(cols, seg_lengths(cols)):
        for vert, t in zip(line, spread(segs)):
            v[vert] = 1.0 - t
    for f in faces:
        for lp in f.loops:
            lp[uv].uv = (u[lp.vert], v[lp.vert])
    return True


class ALLSET_OT_uv_contour(bpy.types.Operator):
    """Lay the selected faces out along their quad grid and stretch them to fill 0-1 (Maya UV > Contour Stretch;
    Blender Follow Active Quads): every face of the selected meshes in object mode"""
    bl_idname = "allset.uv_contour"
    bl_label = "Contour Stretch"
    bl_options = {'REGISTER', 'UNDO'}

    new_uv_set: StringProperty(name="New UV Set", options={'SKIP_SAVE'},
                               description="Project into a new UV map of this name (Maya: Create new UV set)")

    poll = classmethod(lambda cls, context: _mesh_poll(context))

    def execute(self, context):
        done = 0
        new_uv_set(context, self.new_uv_set)
        with _ObjectFaces(context) as obs:
            for ob in obs:
                bm = bmesh.from_edit_mesh(ob.data)
                uv = bm.loops.layers.uv.verify()
                faces = [f for f in bm.faces if f.select and not f.hide]
                quads = [f for f in faces if len(f.verts) == 4]
                if not quads:
                    continue
                if contour_grid(faces, uv, ob.matrix_world):      # a rectangle of quads: Maya's grid
                    _mark_projected(bm, faces)
                    bmesh.update_edit_mesh(ob.data)
                    done += 1
                    continue
                if bm.faces.active not in quads:
                    bm.faces.active = quads[0]
                bmesh.update_edit_mesh(ob.data)
                with context.temp_override(active_object=ob, object=ob, edit_object=ob,
                                           objects_in_mode=[ob], objects_in_mode_unique_data=[ob]):
                    try:
                        _with_faces(context, ob, faces, lambda: bpy.ops.uv.follow_active_quads(mode='LENGTH_AVERAGE'))
                    except RuntimeError:
                        continue
                bm = bmesh.from_edit_mesh(ob.data)
                uv = bm.loops.layers.uv.verify()
                fit_unit([lp for f in bm.faces if f.select and not f.hide for lp in f.loops], uv)
                bmesh.update_edit_mesh(ob.data)
                done += 1
        if not done:
            self.report({'WARNING'}, "Select quad faces (or a mesh) for Contour Stretch.")
            return {'CANCELLED'}
        return {'FINISHED'}
