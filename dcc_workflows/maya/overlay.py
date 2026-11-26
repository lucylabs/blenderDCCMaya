# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya-mode viewport overlay: Y-up axis triad, view names, and a clickable Y-up view cube.

Drawing is a POST_PIXEL draw handler. The view cube's click areas are invisible gizmos
(one per cube part) so Blender handles hover and click for us.
"""

import itertools

import blf
import bpy
import gpu
from gpu_extras.batch import batch_for_shader
from mathutils import Matrix, Vector

from . import axes

_handle = None
_hover = {}  # region pointer -> hovered cube part direction (Maya coords) or None

AXIS_COLORS = {  # Maya axis -> colour (Y green as vertical, Z blue as depth)
    0: (0.90, 0.25, 0.25, 1.0),
    1: (0.45, 0.80, 0.20, 1.0),
    2: (0.25, 0.50, 0.95, 1.0),
}
FACE_NAMES = {
    (0, 0, 1): "FRONT", (0, 0, -1): "BACK",
    (0, 1, 0): "TOP", (0, -1, 0): "BOTTOM",
    (1, 0, 0): "RIGHT", (-1, 0, 0): "LEFT",
}
# Blender-world camera back-axis -> Maya ortho view name
ORTHO_NAMES = (
    ((0, -1, 0), "front"), ((0, 1, 0), "back"),
    ((0, 0, 1), "top"), ((0, 0, -1), "bottom"),
    ((1, 0, 0), "side"), ((-1, 0, 0), "left"),
)
CELL_SPLIT = 0.6  # inner fraction of each cube face that counts as the face itself


def _maya_mode(context):
    from ..prefs import current_mode
    return current_mode(context) == 'MAYA'


def _widget(context):
    from ..prefs import get_prefs
    p = get_prefs(context)
    return p.orient_widget if p else 'TRIAD'


def _scale(context):
    return context.preferences.system.ui_scale


# ---------------------------------------------------------------- view names

def view_name(context):
    rv3d = context.region_data
    space = context.space_data
    if rv3d.view_perspective == 'CAMERA':
        cam = space.camera or context.scene.camera
        return cam.name if cam else "camera"
    if rv3d.view_perspective == 'PERSP':
        return "persp"
    back = rv3d.view_rotation @ Vector((0, 0, 1))
    for d, name in ORTHO_NAMES:
        if back.dot(Vector(d)) > 0.9999:
            return name
    return "ortho"


def _draw_view_name(context):
    region = context.region
    s = _scale(context)
    text = view_name(context)
    blf.size(0, 12 * s)
    w, _h = blf.dimensions(0, text)
    blf.color(0, 0.92, 0.92, 0.92, 1.0)
    blf.enable(0, blf.SHADOW)
    blf.shadow(0, 3, 0, 0, 0, 0.8)
    blf.position(0, (region.width - w) / 2, 14 * s, 0)
    blf.draw(0, text)
    blf.disable(0, blf.SHADOW)


# ---------------------------------------------------------------- shared gpu helpers

def _lines(coords, colors, width):
    shader = gpu.shader.from_builtin('POLYLINE_SMOOTH_COLOR')
    batch = batch_for_shader(shader, 'LINES', {"pos": [(x, y, 0) for x, y in coords], "color": colors})
    shader.uniform_float("viewportSize", gpu.state.viewport_get()[2:])
    shader.uniform_float("lineWidth", width)
    batch.draw(shader)


def _poly(points, color):
    shader = gpu.shader.from_builtin('UNIFORM_COLOR')
    tris = [(points[0], points[i], points[i + 1]) for i in range(1, len(points) - 1)]
    batch = batch_for_shader(shader, 'TRIS', {"pos": [(x, y, 0) for t in tris for x, y in t]})
    shader.uniform_float("color", color)
    batch.draw(shader)


def _cam_rot(context):
    """Rotation taking Blender world vectors to camera space (x right, y up, z toward viewer)."""
    return context.region_data.view_matrix.to_3x3()


# ---------------------------------------------------------------- triad

def _draw_triad(context):
    s = _scale(context)
    length = 28 * s
    origin = Vector((40 * s, 40 * s))
    R = _cam_rot(context)
    tips = []
    for i in range(3):
        d = Vector((0, 0, 0))
        d[i] = 1
        c = R @ axes.to_blender(d)
        tips.append((c.z, i, origin + c.xy * length))
    tips.sort()  # far first
    gpu.state.blend_set('ALPHA')
    for _z, i, tip in tips:
        col = AXIS_COLORS[i]
        _lines([origin, tip], [col, col], 2.0 * s)
    blf.size(0, 11 * s)
    for _z, i, tip in tips:
        d = (tip - origin)
        lbl = tip + (d.normalized() * 7 * s if d.length > 1e-3 else Vector((0, 0)))
        blf.color(0, *AXIS_COLORS[i])
        blf.position(0, lbl.x - 3 * s, lbl.y - 4 * s, 0)
        blf.draw(0, "xyz"[i])
    gpu.state.blend_set('NONE')


# ---------------------------------------------------------------- view cube geometry

def _free_top_right(context):
    """Top-right corner of the window region not covered by overlapping sidebar/headers."""
    region = context.region
    right, top = region.width, region.height
    for r in context.area.regions:
        if r == region or r.width <= 1 or r.height <= 1:
            continue
        # region overlap: these sit on top of the window region instead of beside it
        inside_x = region.x <= r.x < region.x + region.width
        inside_y = region.y <= r.y < region.y + region.height
        if r.type == 'UI' and inside_x and inside_y:
            right = min(right, r.x - region.x)
        elif r.type in {'HEADER', 'TOOL_HEADER'} and inside_y and r.y > region.y + region.height / 2:
            top = min(top, r.y - region.y)
    return right, top


def _cube_layout(context):
    s = _scale(context)
    size = 32 * s
    right, top = _free_top_right(context)
    center = Vector((right - 62 * s, top - 62 * s))
    return center, size


def cube_cells(context):
    """Visible cube cells as (part_dir, polygon_2d, depth, face_dir).

    part_dir / face_dir are Maya-space integer tuples. A face's 3x3 grid of cells maps to
    face (centre), edge, or corner parts, like a view cube.
    """
    center, size = _cube_layout(context)
    R = _cam_rot(context)
    a = CELL_SPLIT
    bounds = ((-1.0, -a), (-a, a), (a, 1.0))
    cells = []
    for face in FACE_NAMES:
        n = Vector(face)
        if (R @ axes.to_blender(n)).z <= 1e-4:
            continue
        k = [i for i in range(3) if face[i] != 0][0]
        u_i, v_i = [i for i in range(3) if i != k]
        u = Vector((0, 0, 0)); u[u_i] = 1
        v = Vector((0, 0, 0)); v[v_i] = 1
        for (iu, (u0, u1)), (iv, (v0, v1)) in itertools.product(enumerate(bounds), enumerate(bounds)):
            part = Vector(face) + u * (iu - 1) + v * (iv - 1)
            corners3 = [n + u * uu + v * vv for uu, vv in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
            cam = [R @ axes.to_blender(p) for p in corners3]
            poly = [center + c.xy * size for c in cam]
            depth = sum(c.z for c in cam) / 4
            cells.append((tuple(int(x) for x in part), poly, depth, face))
    return cells


def _point_in_poly(pt, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > pt[1]) != (yj > pt[1]) and pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi + 1e-12) + xi:
            inside = not inside
        j = i
    return inside


def _draw_viewcube(context):
    cells = cube_cells(context)
    hovered = _hover.get(context.region.as_pointer())
    gpu.state.blend_set('ALPHA')
    edges = []
    for part, poly, _d, _f in sorted(cells, key=lambda c: c[2]):
        is_face = sum(abs(x) for x in part) == 1
        if part == hovered:
            col = (0.45, 0.65, 0.95, 0.95)
        else:
            col = (0.80, 0.80, 0.80, 0.85) if is_face else (0.72, 0.72, 0.72, 0.85)
        _poly(poly, col)
        edges += [poly[0], poly[1], poly[1], poly[2], poly[2], poly[3], poly[3], poly[0]]
    if edges:
        line = (0.35, 0.35, 0.35, 0.6)
        _lines(edges, [line] * len(edges), 1.0)

    # face labels
    s = _scale(context)
    center, size = _cube_layout(context)
    R = _cam_rot(context)
    blf.size(0, 8.5 * s)
    for face, name in FACE_NAMES.items():
        c = R @ axes.to_blender(Vector(face))
        if c.z < 0.35:
            continue
        p = center + c.xy * size
        w, h = blf.dimensions(0, name)
        blf.color(0, 0.15, 0.15, 0.15, min(1.0, (c.z - 0.35) * 3))
        blf.position(0, p.x - w / 2, p.y - h / 2, 0)
        blf.draw(0, name)
    gpu.state.blend_set('NONE')


def _draw_callback():
    context = bpy.context
    if not _maya_mode(context) or context.region_data is None:
        return
    w = _widget(context)
    if w in {'TRIAD', 'BOTH'}:
        _draw_triad(context)
    if w in {'VIEWCUBE', 'BOTH'}:
        _draw_viewcube(context)
    _draw_view_name(context)


# ---------------------------------------------------------------- view cube interaction

def view_rotation_from(direction_maya):
    """Quaternion for a view looking from `direction_maya` toward the origin, Maya Y up."""
    z = axes.to_blender(Vector(direction_maya)).normalized()  # camera back axis
    if abs(z.z) > 0.999:
        up = Vector((0, 1 if z.z > 0 else -1, 0))  # top/bottom: same as Blender's views
    else:
        up = Vector((0, 0, 1))
    x = up.cross(z).normalized()
    y = z.cross(x)
    return Matrix((x, y, z)).transposed().to_quaternion()


class DCC_OT_maya_viewcube(bpy.types.Operator):
    """Rotate the view to look from this side of the view cube"""
    bl_idname = "dcc.maya_viewcube"
    bl_label = "View Cube"
    bl_options = {'INTERNAL'}

    direction: bpy.props.IntVectorProperty(size=3)

    @classmethod
    def poll(cls, context):
        return context.region_data is not None

    def execute(self, context):
        rv3d = context.region_data
        if rv3d.view_perspective == 'CAMERA':
            rv3d.view_perspective = 'PERSP'
        rv3d.view_rotation = view_rotation_from(tuple(self.direction))
        return {'FINISHED'}


class DCC_GT_maya_viewcube_part(bpy.types.Gizmo):
    bl_idname = "DCC_GT_maya_viewcube_part"
    __slots__ = ("part",)

    def draw(self, context):
        pass  # drawn by the overlay draw handler

    def test_select(self, context, location):
        part = getattr(self, "part", None)
        for p, poly, _d, _f in cube_cells(context):
            if p == part and _point_in_poly(location, poly):
                return 0
        return -1


class DCC_GGT_maya_viewcube(bpy.types.GizmoGroup):
    bl_idname = "DCC_GGT_maya_viewcube"
    bl_label = "Maya View Cube"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'WINDOW'
    bl_options = {'PERSISTENT'}

    @classmethod
    def poll(cls, context):
        return _maya_mode(context) and _widget(context) in {'VIEWCUBE', 'BOTH'}

    def setup(self, context):
        self.parts = []
        for d in itertools.product((-1, 0, 1), repeat=3):
            if d == (0, 0, 0):
                continue
            gz = self.gizmos.new(DCC_GT_maya_viewcube_part.bl_idname)
            gz.part = d
            props = gz.target_set_operator("dcc.maya_viewcube")
            props.direction = d
            self.parts.append(gz)

    def draw_prepare(self, context):
        hovered = None
        for gz in self.parts:
            if gz.is_highlight:
                hovered = gz.part
        _hover[context.region.as_pointer()] = hovered


classes = (DCC_OT_maya_viewcube, DCC_GT_maya_viewcube_part, DCC_GGT_maya_viewcube)


def register():
    global _handle
    for c in classes:
        bpy.utils.register_class(c)
    _handle = bpy.types.SpaceView3D.draw_handler_add(_draw_callback, (), 'WINDOW', 'POST_PIXEL')


def unregister():
    global _handle
    if _handle is not None:
        bpy.types.SpaceView3D.draw_handler_remove(_handle, 'WINDOW')
        _handle = None
    for c in reversed(classes):
        bpy.utils.unregister_class(c)
    _hover.clear()
