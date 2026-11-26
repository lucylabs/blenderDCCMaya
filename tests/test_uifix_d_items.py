"""uifix lane D: Maya window / editor items mapped to kit actions (ui/menu_map_uifix_d.py, operators/uifix_d_ops.py)
and the FX option windows (operators/option_windows_uifix_d.py) whose fields drive Blender's force fields, collision,
soft body, fluid, rigid body and rigid body constraint settings. Y-up display: the windows read Maya's axes."""
from importlib import import_module

import bpy
from mathutils import Vector

import kit

UP_AXIS = 'Y'

menu_map = import_module(kit.MODULE + ".ui.menu_map")
mmd = import_module(kit.MODULE + ".ui.menu_map_uifix_d")
ow = import_module(kit.MODULE + ".operators.option_windows")
owd = import_module(kit.MODULE + ".operators.option_windows_uifix_d")
units = import_module(kit.MODULE + ".operators.units")
mob = import_module(kit.MODULE + ".ui.menu_option_box")
notices = import_module(kit.MODULE + ".ui.notices")
TOL = 1e-4


def _clear():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    if bpy.context.scene.rigidbody_world is not None:
        bpy.ops.rigidbody.world_remove()


def _cube(name, x=0.0):
    bpy.ops.mesh.primitive_cube_add(location=(x, 0.0, 0.0))
    ob = bpy.context.active_object
    ob.name = name
    return ob


def _run(key, **values):
    res = ow.run(ow._BY_KEY[key], bpy.context, values)
    assert not isinstance(res, str), res
    return res


def test_mapped_items_resolve_to_registered_operators():
    assert len(mmd.MAP) >= 14
    for path, action in mmd.MAP.items():
        s = menu_map.spec(path)
        assert s is not None and menu_map.MAP[path] == action, path
        mod, name = s[1].split(".")
        assert getattr(getattr(bpy.ops, mod), name).get_rna_type() is not None, (path, s[1])
        for prop in s[2]:
            assert prop in getattr(getattr(bpy.ops, mod), name).get_rna_type().properties, (path, prop)


def test_mapped_items_with_a_substitute_say_so():
    for path in ("Windows/UI Elements/Range Slider", "Display/Show/Camera Manipulators", "Windows/General Editors/Viewport",
                 "Windows/Relationship Editors/Dynamic Relationships", "Windows/Rendering Editors/Rendering Flags",
                 "nHair/Scale Hair Tool"):
        sub, line = notices.NOTICES[path]
        assert sub and "Blender" in line, path


def test_preferences_item():
    assert menu_map.MAP["Playback/Set Range to/Preferences"][1] == {"category": 'TIME_SLIDER'}
    assert "Cache/Alembic Cache/About Alembic..." in mmd.MAP      # a web page: the mapping only, never opened


def test_manipulators_and_range_slider_ops_run():
    for kind in ('CAMERA', 'LIGHT'):
        for show in (False, True):
            assert bpy.ops.allset.manipulators_display(kind=kind, show=show) == {'FINISHED'}
    spaces = [a.spaces.active for w in bpy.context.window_manager.windows for a in w.screen.areas
              if a.type == 'VIEW_3D']
    for space in spaces:
        assert space.show_gizmo_light_size and space.show_gizmo_camera_lens
    timelines = [a for w in bpy.context.window_manager.windows for a in w.screen.areas
                 if a.type == 'DOPESHEET_EDITOR' and a.spaces.active.mode == 'TIMELINE']
    if timelines:
        was = timelines[0].spaces.active.show_region_header
        assert bpy.ops.allset.range_slider_toggle() == {'FINISHED'}
        assert timelines[0].spaces.active.show_region_header is (not was)
        assert bpy.ops.allset.range_slider_toggle(show='SHOW') == {'FINISHED'}
        assert timelines[0].spaces.active.show_region_header


def test_field_windows_open_from_their_menu_items():
    for path in ("Fields/Solvers/Air", "Fields/Solvers/Gravity", "Fields/Solvers/Newton", "Fields/Solvers/Vortex",
                 "nParticles/Make Collide", "Fields/Solvers/Create Hinge Constraint", "nParticles/Soft Body"):
        assert mob.option_kind(path) == "window", path
    assert ow.find_path("Fields/Solvers/Air").title == "Air Options"


def test_field_windows_drive_the_force_field():
    _clear()
    k = units.maya_unit(bpy.context.scene)
    _run("field_newton", name="pull", magnitude=3.0, attenuation=2.0, min_distance=0.5)
    ob = bpy.context.active_object
    assert ob.name == "pull" and ob.field.type == 'FORCE'
    assert abs(ob.field.strength + 3.0) < TOL, "Maya's Newton pulls: Blender's Force strength is negative"
    assert abs(ob.field.falloff_power - 2.0) < TOL and ob.field.use_min_distance
    assert abs(ob.field.distance_min - 0.5 * k) < TOL and not ob.field.use_max_distance
    _run("field_air", use_max=True, max_distance=7.0)
    ob = bpy.context.active_object
    assert ob.field.type == 'WIND' and abs(ob.field.strength - 4.0) < TOL
    assert ob.field.use_max_distance and abs(ob.field.distance_max - 7.0 * k) < TOL
    z = ob.rotation_euler.to_matrix() @ Vector((0, 0, 1))
    assert (z - Vector((0, 0, 1))).length < TOL, "Air Direction Y (Maya up) blows up"
    _run("field_gravity")
    z = bpy.context.active_object.rotation_euler.to_matrix() @ Vector((0, 0, 1))
    assert (z - Vector((0, 0, -1))).length < TOL, "Gravity Y -1 blows down"
    _run("field_uniform", dx=0.0, dy=0.0, dz=1.0)
    z = bpy.context.active_object.rotation_euler.to_matrix() @ Vector((0, 0, 1))
    assert (z - Vector((0, -1, 0))).length < TOL, "Maya +Z = Blender -Y"
    _run("field_turbulence", frequency=4.0)
    assert abs(bpy.context.active_object.field.size - 0.25) < TOL
    _run("field_drag", magnitude=0.3)
    assert abs(bpy.context.active_object.field.linear_drag - 0.3) < TOL
    _clear()


def test_collide_soft_and_fluid_windows():
    _clear()
    a = _cube("a")
    _run("ncollide", resilience=0.25, friction=0.5, offset=0.1)
    assert any(md.type == 'COLLISION' for md in a.modifiers)
    assert abs(a.collision.damping_factor - 0.75) < TOL and abs(a.collision.friction_factor - 0.5) < TOL
    assert abs(a.collision.thickness_outer - 0.1 * units.maya_unit(bpy.context.scene)) < TOL
    before = set(bpy.data.objects)
    _run("soft_body", creation=owd.SOFT_CHOICES[1], hide=True)
    copy = (set(bpy.data.objects) - before).pop()
    assert any(md.type == 'SOFT_BODY' for md in copy.modifiers)
    assert not any(md.type == 'SOFT_BODY' for md in a.modifiers) and a.hide_get()
    _clear()
    b = _cube("b")
    assert owd._run_fluid_collide(bpy.context, {}) == {'FINISHED'}
    assert any(md.type == 'FLUID' and md.fluid_type == 'EFFECTOR' for md in b.modifiers)
    _clear()


def test_rigid_body_windows():
    _clear()
    a, b = _cube("a"), _cube("b", 3.0)
    for ob in (a, b):
        ob.select_set(True)
    _run("rigid_passive", mass=2.0, static_friction=0.4, bounciness=0.1, damping=0.3)
    for ob in (a, b):
        rb = ob.rigid_body
        assert rb.type == 'PASSIVE' and abs(rb.mass - 2.0) < TOL and abs(rb.friction - 0.4) < TOL
        assert abs(rb.restitution - 0.1) < TOL and abs(rb.linear_damping - 0.3) < TOL
    _run("rigid_active")
    assert a.rigid_body.type == 'ACTIVE' and abs(a.rigid_body.restitution - 0.6) < TOL
    before = set(bpy.data.objects)
    _run("rigid_hinge", name="hinge1", interpenetrate=True)
    new = [ob for ob in set(bpy.data.objects) - before if ob.rigid_body_constraint is not None]
    assert new and new[0].name == "hinge1" and new[0].rigid_body_constraint.type == 'HINGE'
    assert new[0].rigid_body_constraint.disable_collisions
    assert isinstance(ow.run(ow._BY_KEY["rigid_pin"], bpy.context, {"type": "Barrier"}), str)
    _clear()


def test_ocean_window_makes_a_preview_plane():
    _clear()
    _run("ocean", plane_size=4.0)
    ob = bpy.context.active_object
    k = units.maya_unit(bpy.context.scene)
    assert ob.type == 'MESH' and any(md.type == 'OCEAN' for md in ob.modifiers)
    assert abs(max(ob.dimensions.x, ob.dimensions.y) - 4.0 * k) < 1e-3
    _clear()
    a = _cube("a")
    _run("ocean", preview_plane=False)
    assert any(md.type == 'OCEAN' for md in a.modifiers) and len(bpy.data.objects) == 1
    _clear()
