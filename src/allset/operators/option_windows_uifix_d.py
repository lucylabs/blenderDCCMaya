# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the uifix lane (FX / Rendering menus); same spec as operators/option_windows_spec.py.
Titles, labels, order, defaults and choices follow GUI Maya 2027.3 (parity/ui recordings).

Fields > Solvers > Air / Drag / Gravity / Newton / Radial / Turbulence / Uniform / Vortex: a Blender force field
(``object.effector_add``) at the origin, its settings from the window: Magnitude = Strength (Newton: Blender's Force
pushes away, Maya's Newton pulls, so the sign flips; Drag: Linear drag), Attenuation = Falloff power (sphere falloff),
Use max distance / Max distance and Newton's Min distance = the field's distances (Maya units), Direction / Axis = the
field's Z axis (Blender fields blow along their local Z), Turbulence Frequency = 1 / Size. The name field names the
object. What Blender's fields have no setting for is listed greyed.
"""

import bpy
from mathutils import Vector

from . import scene_axes
from .option_windows import F, Window
from .option_windows_spec import _k

_VOLUME = ("Volume shape (Blender fields have no volume shapes)", "Volume exclusion", "Volume offset X",
           "Volume offset Y", "Volume offset Z", "Volume sweep", "Section radius")


def _direction(v, names):
    d = Vector(tuple(float(v[n]) for n in names))
    if scene_axes.yup():
        d = Vector(scene_axes.from_yup(d))
    return d


def _field_run(btype, kind):
    def run(context, v):
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        res = bpy.ops.object.effector_add('EXEC_DEFAULT', type=btype, location=(0.0, 0.0, 0.0))
        ob = context.active_object
        if res != {'FINISHED'} or ob is None or ob.field is None:
            return res
        fld, k = ob.field, _k(context)
        mag = float(v["magnitude"])
        if kind == "drag":
            fld.linear_drag = mag
        else:
            fld.strength = -mag if kind == "newton" else mag
        fld.falloff_type = 'SPHERE'
        fld.falloff_power = float(v["attenuation"])
        fld.use_max_distance = bool(v["use_max"])
        fld.distance_max = float(v["max_distance"]) * k
        if kind == "newton":
            fld.use_min_distance = True
            fld.distance_min = float(v["min_distance"]) * k
        if kind == "turbulence":
            fld.size = 1.0 / max(float(v["frequency"]), 1e-6)
        names = {"air": ("dx", "dy", "dz"), "uniform": ("dx", "dy", "dz"), "gravity": ("dx", "dy", "dz"),
                 "vortex": ("ax", "ay", "az")}.get(kind)
        if kind == "drag" and v.get("use_direction"):
            names = ("dx", "dy", "dz")
        if names:
            d = _direction(v, names)
            if d.length > 1e-9:
                q = d.to_track_quat('Z', 'Y')
                if ob.rotation_mode in ('QUATERNION', 'AXIS_ANGLE'):
                    ob.rotation_mode = 'XYZ'
                ob.rotation_euler = q.to_euler(ob.rotation_mode)      # Maya's rotate order on a new object
        name = (v.get("name") or "").strip()
        if name:
            ob.name = name
        return res
    return run


def _common(label, mag, att):
    return [F("name", f"{label} field name:", "string", ""),
            F("magnitude", "Magnitude:", "float", mag, lo=-1000.0, hi=1000.0),
            F("attenuation", "Attenuation:", "float", att, lo=0.0, hi=10.0)]


def _distance(use, dist):
    return [F("use_max", "Use max distance:", "bool", use),
            F("max_distance", "Max distance:", "length", dist, lo=0.0, hi=1000.0)]


def _xyz(prefix, labels, default):
    return [F(f"{prefix}{a}", label, "float", d, lo=-1.0, hi=1.0) for a, label, d in zip("xyz", labels, default)]


_DIR = ("Direction X:", "Direction Y:", "Direction Z:")
_XDIR = ("X direction:", "Y direction:", "Z direction:")


def _enabled(values, name):
    if name == "max_distance":
        return bool(values["use_max"])
    return True


def _window(key, title, path, btype, kind, fields, missing=()):
    return Window(key, title, "Create", None, fields, _field_run(btype, kind), paths=(path,),
                  missing=tuple(missing) + _VOLUME, enabled=_enabled)


WINDOWS = [
    _window("field_air", "Air Options", "Fields/Solvers/Air", 'WIND', "air",
            _common("Air", 4.0, 1.0) + _xyz("d", _DIR, (0.0, 1.0, 0.0)) + _distance(True, 20.0),
            missing=("Speed (Blender's wind has a strength only)", "Inherit velocity", "Inherit rotation",
                     "Component only", "Enable spread", "Wind / Wake / Fan presets")),
    _window("field_drag", "Drag Options", "Fields/Solvers/Drag", 'DRAG', "drag",
            _common("Drag", 0.05, 1.0) + [F("use_direction", "Use direction:", "bool", False)]
            + _xyz("d", _XDIR, (0.0, 0.0, 0.0)) + _distance(False, 0.0)),
    _window("field_gravity", "Gravity Options", "Fields/Solvers/Gravity", 'WIND', "gravity",
            _common("Gravity", 9.8, 0.0) + _xyz("d", _XDIR, (0.0, -1.0, 0.0)) + _distance(False, 0.0)),
    _window("field_newton", "Newton Options", "Fields/Solvers/Newton", 'FORCE', "newton",
            _common("Newton", 5.0, 1.0) + [F("min_distance", "Min distance:", "length", 0.2, lo=0.0, hi=100.0)]
            + _distance(False, 0.0)),
    _window("field_radial", "Radial Options", "Fields/Solvers/Radial", 'FORCE', "radial",
            _common("Radial", 5.0, 1.0) + _distance(True, 20.0),
            missing=("Radial type (Blender's Force falls off by its falloff power only)",)),
    _window("field_turbulence", "Turbulence Options", "Fields/Solvers/Turbulence", 'TURBULENCE', "turbulence",
            _common("Turbulence", 5.0, 1.0) + [F("frequency", "Frequency:", "float", 1.0, lo=0.0, hi=100.0)]
            + _distance(False, 0.0),
            missing=("Phase X", "Phase Y", "Phase Z", "Noise level", "Noise ratio (Blender's turbulence has a "
                     "seed and a noise amount)")),
    _window("field_uniform", "Uniform Options", "Fields/Solvers/Uniform", 'WIND', "uniform",
            _common("Uniform", 5.0, 1.0) + _xyz("d", _DIR, (1.0, 0.0, 0.0)) + _distance(False, 0.0)),
    _window("field_vortex", "Vortex Options", "Fields/Solvers/Vortex", 'VORTEX', "vortex",
            _common("Vortex", 5.0, 1.0) + _xyz("a", ("Axis X:", "Axis Y:", "Axis Z:"), (0.0, 1.0, 0.0))
            + _distance(False, 0.0)),
]


# --- nParticles / nCloth / Fluids collide and create ---------------------------------------------------------------

def _selected_meshes(context):
    obs = [ob for ob in context.selected_objects if ob.type == 'MESH']
    if not obs:
        raise RuntimeError("Select one or more meshes.")
    return obs


def _run_collide(context, v):
    """nParticles > Make Collide: a Collision modifier with Maya's Resilience (Blender damping = 1 - resilience),
    Friction and Offset (outer thickness, Maya units)."""
    obs = _selected_meshes(context)
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in obs:
        if not any(md.type == 'COLLISION' for md in ob.modifiers):
            ob.modifiers.new("Collision", 'COLLISION')
        col = ob.collision
        col.damping_factor = min(max(1.0 - float(v["resilience"]), 0.0), 1.0)
        col.friction_factor = min(max(float(v["friction"]), 0.0), 1.0)
        col.thickness_outer = float(v["offset"]) * _k(context)
    return {'FINISHED'}


def _run_modifier(kind):
    def run(context, v):
        _selected_meshes(context)
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        return bpy.ops.object.modifier_add('EXEC_DEFAULT', type=kind, use_selected_objects=True)
    return run


def _run_fluid_collide(context, v):
    _selected_meshes(context)
    return bpy.ops.allset.fluid_collide('EXEC_DEFAULT')


def _run_fluid_resolution(context, v):
    """Blender's domain has one resolution (divisions along its longest side): the largest of X / Y / Z."""
    return bpy.ops.allset.fluid_resolution('EXEC_DEFAULT', resolution=max(6, int(max(v["rx"], v["ry"], v["rz"]))))


SOFT_CHOICES = ("Make soft", "Duplicate, make copy soft", "Duplicate, make original soft")


def _run_soft(context, v):
    """nParticles > Soft Body: a Soft Body modifier on the selected meshes, or on a copy / the original after a
    duplicate (Hide non-soft object hides the other one)."""
    obs = _selected_meshes(context)
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    choice = v["creation"]
    for ob in obs:
        soft, other = ob, None
        if choice != SOFT_CHOICES[0]:
            copy = ob.copy()
            copy.data = ob.data.copy()
            for coll in ob.users_collection:
                coll.objects.link(copy)
            soft, other = (copy, ob) if choice == SOFT_CHOICES[1] else (ob, copy)
            if v["hide"]:
                other.hide_set(True)
        if not any(md.type == 'SOFT_BODY' for md in soft.modifiers):
            soft.modifiers.new("Softbody", 'SOFT_BODY')
    return {'FINISHED'}


def _soft_enabled(values, name):
    return name == "creation" or values["creation"] != SOFT_CHOICES[0]


_SOLVER = "Solver (Blender has no nucleus solver: each object simulates on its own)"

WINDOWS += [
    Window("ncollide", "Collision Options", "Create", None, [
        F("resilience", "Resilience:", "float", 1.0, lo=0.0, hi=1.0),
        F("friction", "Friction:", "float", 0.0, lo=0.0, hi=1.0),
        F("offset", "Offset:", "length", 0.01, lo=0.0, hi=1.0),
    ], _run_collide, paths=("nParticles/Make Collide",)),
    Window("ncloth_create", "Create nCloth Options", "Create Cloth", None, [], _run_modifier('CLOTH'),
           paths=("nCloth/Create nCloth",),
           missing=("Local / World Space Output (Blender's cloth deforms the mesh itself)", _SOLVER)),
    Window("ncloth_passive", "Make Collide Options", "Make Collide", None, [], _run_modifier('COLLISION'),
           paths=("nCloth/Create Passive Collider",), missing=(_SOLVER,)),
    Window("fluid_collide", "Make Collide Options", "Apply and Close", None, [], _run_fluid_collide,
           paths=("Fluids/Make Collide",),
           missing=("Tessellation factor (Mantaflow voxelizes the collider mesh itself)",)),
    Window("fluid_resolution", "Edit Fluid Resolution Options", "Apply and Close", None, [
        F("rx", "X resolution:", "int", 10, lo=1, hi=1000),
        F("ry", "Y resolution:", "int", 10, lo=1, hi=1000),
        F("rz", "Z resolution:", "int", 10, lo=1, hi=1000),
    ], _run_fluid_resolution, paths=("Fluids/Edit Fluid Resolution",),
        missing=("Rebuild initial state (Blender bakes the domain again)",
                 "Separate X / Y / Z resolutions (Blender's domain uses the largest, along its longest side)")),
    Window("soft_body", "Soft Options", "Create", None, [
        F("creation", "Creation options:", "enum", SOFT_CHOICES[0], items=SOFT_CHOICES),
        F("hide", "Hide non-soft object:", "bool", False),
    ], _run_soft, paths=("nParticles/Soft Body",), enabled=_soft_enabled,
        missing=("Duplicate input graph", "Make non-soft a goal (Blender's soft body goal is a vertex group)",
                 "Weight")),
]


# --- Fields > Solvers rigid bodies and constraints ------------------------------------------------------------------

def _rigid_run(context, v):
    obs = _selected_meshes(context)
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    if context.view_layer.objects.active not in obs:
        context.view_layer.objects.active = obs[0]
    res = bpy.ops.rigidbody.objects_add('EXEC_DEFAULT', type='ACTIVE' if v["active"] else 'PASSIVE')
    for ob in obs:
        rb = ob.rigid_body
        if rb is None:
            continue
        rb.mass = max(float(v["mass"]), 0.001)
        rb.friction = float(v["static_friction"])
        rb.restitution = float(v["bounciness"])
        rb.linear_damping = rb.angular_damping = min(max(float(v["damping"]), 0.0), 1.0)
    return res


def _rigid(key, path, active):
    return Window(key, "Rigid Options", "Create", None, [
        F("active", "Active", "bool", active),
        F("mass", "Mass:", "float", 1.0, lo=0.001, hi=1000.0),
        F("static_friction", "Static friction:", "float", 0.2, lo=0.0, hi=1.0),
        F("bounciness", "Bounciness:", "float", 0.6, lo=0.0, hi=1.0),
        F("damping", "Damping:", "float", 0.0, lo=0.0, hi=1.0),
    ], _rigid_run, paths=(path,),
        missing=("Rigid body name (Blender keeps the rigid body on the object)", "Particle collision",
                 "Set center of mass (Blender uses the object's origin)", "Center of mass",
                 "Dynamic friction (Blender has one friction)", "Impulse", "Impulse position", "Spin impulse",
                 "Center of mass / impulse X, Y, Z"))


CON_TYPES = ("Nail", "Pin", "Hinge", "Spring", "Barrier")
_BLENDER_CON = {"Nail": 'POINT', "Pin": 'POINT', "Hinge": 'HINGE', "Spring": 'GENERIC_SPRING'}


def _con_run(context, v):
    """A Blender rigid body constraint between the selected rigid bodies (Selected to Active); Interpenetrate =
    Disable Collisions; the name names the constraint object."""
    kind = _BLENDER_CON.get(v["type"])
    if kind is None:
        raise RuntimeError("Blender has no barrier constraint: use a passive rigid body as the barrier.")
    before = set(bpy.data.objects)
    res = bpy.ops.rigidbody.connect('EXEC_DEFAULT', con_type=kind)
    name = (v.get("name") or "").strip()
    for ob in set(bpy.data.objects) - before:
        if ob.rigid_body_constraint is not None:
            ob.rigid_body_constraint.disable_collisions = bool(v["interpenetrate"])
            if name:
                ob.name = name
    return res


def _con(key, path, kind):
    return Window(key, "Constraint Options", "Create", None, [
        F("name", "Constraint name:", "string", ""),
        F("type", "Constraint type:", "enum", kind, items=CON_TYPES),
        F("interpenetrate", "Interpenetrate:", "bool", False),
    ], _con_run, paths=(path,),
        missing=("Set initial position (Blender places the constraint at the bodies' centre)",
                 "Initial position X, Y, Z", "Initial orientation X, Y, Z"))


WINDOWS += [
    _rigid("rigid_active", "Fields/Solvers/Create Active Rigid Body", True),
    _rigid("rigid_passive", "Fields/Solvers/Create Passive Rigid Body", False),
    _con("rigid_pin", "Fields/Solvers/Create Pin Constraint", "Pin"),
    _con("rigid_hinge", "Fields/Solvers/Create Hinge Constraint", "Hinge"),
    _con("rigid_spring", "Fields/Solvers/Create Spring Constraint", "Spring"),
]


def _run_ocean(context, v):
    """Fluids > Ocean: with Create preview plane a plane of Preview plane size (Maya units) at the origin carries
    Blender's Ocean modifier (its spatial size = the plane's); without it the selected meshes get the modifier."""
    if context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    size = float(v["plane_size"]) * _k(context)
    if v["preview_plane"]:
        bpy.ops.mesh.primitive_plane_add(size=size, location=(0.0, 0.0, 0.0))
        obs = [context.active_object]
        obs[0].name = "oceanPreviewPlane"
    else:
        obs = _selected_meshes(context)
    for ob in obs:
        md = next((m for m in ob.modifiers if m.type == 'OCEAN'), None) or ob.modifiers.new("Ocean", 'OCEAN')
        if v["preview_plane"]:
            md.spatial_size = max(1, round(size))
    return {'FINISHED'}


WINDOWS += [
    Window("ocean", "Create Ocean", "Create Ocean", None, [
        F("preview_plane", "", "bool", True, text="Create preview plane"),
        F("plane_size", "Preview plane size:", "length", 10.0, lo=0.0, hi=1000.0),
    ], _run_ocean, paths=("Fluids/Ocean",),
        enabled=lambda values, name: name != "plane_size" or bool(values["preview_plane"]),
        missing=("Attach to camera (Blender's Ocean modifier is a fixed patch)",)),
]
