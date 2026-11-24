"""DCC Workflows fork, Y-up display: corner triad, manipulator colours and frames, Transform modal X / Y / Z keys,
new objects' rotate order, option-window scene axes (primitives, NURBS circle, Joint Tool, Shrink Wrap), Planar,
Mirror, Symmetry, primitive history, Reorder Rotation and Align Objects. Each case is checked with Up Axis 'Y' and
'Z'. Opts in to Y-up."""

import math
from importlib import import_module

import bpy
from mathutils import Euler, Vector

import kit

UP_AXIS = 'Y'


def _m(name):
    return import_module(kit.MODULE + "." + name)


geo = _m("ui.view_furniture_geometry")
mp = _m("ui.manipulator")
mf = _m("ui.manipulator_frame")
sa = _m("operators.scene_axes")
ow = _m("operators.option_windows")
me = _m("operators.menu_extras")
mm = _m("operators.mesh_maya")
sym = _m("operators.symmetry")
ph = _m("operators.prim_history")
create = _m("operators.create")
mod = _m("operators.modify_maya")
sn = _m("operators.snap_align")
km = _m("keymap")
spec = _m("operators.option_windows_spec")


def close(a, b, e=1e-5):
    return all(abs(x - y) < e for x, y in zip(a, b))


def test_viewport_creation_and_option_axes():
    checks = kit.Checks()
    try:
        for mode in (True, False):
            kit.set_up_axis('Y' if mode else 'Z'); M = "Y" if mode else "Z"
            # triad, front view (looking along +Blender Y)
            q = Euler((math.pi / 2, 0, 0)).to_quaternion()
            t = {i: (end, d) for i, end, d in geo.triad(q, (0, 0), 10)}
            if mode:
                checks(f"{M} triad y up", t[1][0][1] > 9.9 and abs(t[1][0][0]) < 1e-4)
                checks(f"{M} triad z toward viewer", t[2][1] > 0.99)
            else:
                checks(f"{M} triad z up", t[2][0][1] > 9.9)
                checks(f"{M} triad y away", t[1][1] < -0.99)
            # default persp (Blender default view rotation)
            qp = Euler((math.radians(63.6), 0, math.radians(46.7))).to_quaternion()
            tp = {i: (end, d) for i, end, d in geo.triad(qp, (0, 0), 10)}
            if mode:
                checks(f"{M} persp: z points down-left toward viewer", tp[2][1] > 0 and tp[1][0][1] > 0)
            c = mp.display_colours(mode)
            base = mp.axis_colours()
            checks(f"{M} colours", (c['Z'] == base['Y'] and c['Y'] == base['Z']) if mode else c == base)
            arrow = mf._axis_rot('Y', mode) @ Vector((0, 0, 1))
            checks(f"{M} Y arrow dir", close(arrow, (0, -1, 0) if mode else (0, 1, 0)))
            for pl in ('XY', 'YZ', 'XZ'):
                r = mf._plane_rot(pl, mode)
                checks(f"{M} plane rot {pl} is rotation", abs(r.determinant() - 1) < 1e-6)
            class C: mode = 'OBJECT'
            checks(f"{M} yup_frame global", mf.yup_frame(C, 'GLOBAL') == mode)
            C.mode = 'POSE'
            checks(f"{M} yup_frame pose local off", mf.yup_frame(C, 'LOCAL') is False)
            # keymap modal data
            data = km.generate_data()
            items = next(c for n, a, c in data if n == "Transform Modal Map")["items"]
            yk = [i[0] for i in items if i[1].get("type") == "Y" and not i[1].get("shift")]
            zk = [i[0] for i in items if i[1].get("type") == "Z" and not i[1].get("shift")]
            ysk = [i[0] for i in items if i[1].get("type") == "Y" and i[1].get("shift")]
            checks(f"{M} modal Y key {yk}", yk == (["AXIS_Z"] if mode else ["AXIS_Y"]))
            checks(f"{M} modal Z key {zk}", zk == (["AXIS_Y"] if mode else ["AXIS_Z"]))
            checks(f"{M} modal Shift+Y {ysk}", ysk == (["PLANE_Z"] if mode else ["PLANE_Y"]))
            # creation
            bpy.ops.wm.read_homefile(use_empty=True)
            ctx = bpy.context
            ob = create.create(ctx, 'CUBE')
            checks(f"{M} cube rotation_mode {ob.rotation_mode}", ob.rotation_mode == ('XZY' if mode else 'XYZ'))
            try:
                cam = create.create(ctx, 'CAMERA')
            except AttributeError:          # allset_renderable registers with Maya mode only
                cam = ctx.view_layer.objects.active
            checks(f"{M} camera rotation_mode {cam.rotation_mode}", cam.rotation_mode == ('XZY' if mode else 'XYZ'))
            checks(f"{M} camera still level", close(cam.matrix_world.to_3x3() @ Vector((0, 0, -1)), (0, 1, 0)))
            loc = create.create(ctx, 'LOCATOR')
            checks(f"{M} locator rotation_mode", loc.rotation_mode == ('XZY' if mode else 'XYZ'))
            j = create.create(ctx, 'JOINT')
            checks(f"{M} joint bone XYZ", j.pose.bones[0].rotation_mode == 'XYZ')
            sq = create.create(ctx, 'NURBS_SQUARE')
            checks(f"{M} nurbsSquare parts", all(c.rotation_mode == ('XZY' if mode else 'XYZ') for c in sq.children))
            # option windows: primitive axis default and run conversion
            w = ow._BY_KEY.get("cylinder") or next(x for x in ow.WINDOWS if any(f.name == "axis" for f in x.fields))
            d = w.defaults()
            checks(f"{M} {w.key} axis default {d.get('axis')}", d.get("axis") == ("Y" if mode else "Z"))
            sc = w.to_scene(d)
            checks(f"{M} {w.key} default runs scene Z", sc["axis"] == "Z")
            checks(f"{M} _AXES Z -> node up", spec._AXES[sc["axis"]] == (0.0, 1.0, 0.0) or close(spec._AXES[sc["axis"]], (0, 1, 0)))
            circ = ow._BY_KEY["nurbs_circle"] if "nurbs_circle" in ow._BY_KEY else None
            if circ:
                dc = circ.defaults()
                checks(f"{M} nurbs circle normal default {dc.get('axis')} {dc.get('axis_definition')}",
                      dc.get("axis") == ("Y" if mode else "Z") and close(dc["axis_definition"], (0, 1, 0) if mode else (0, 0, 1)))
            jt = ow._BY_KEY["joint_tool"]
            dj = jt.defaults()
            checks(f"{M} joint tool sao default {dj['secondary_world']}{dj['secondary_sign']}",
                  (dj["secondary_world"], dj["secondary_sign"]) == (("Y", "+") if mode else ("Z", "+")))
            scj = jt.to_scene({**dj, "secondary_world": "Z", "secondary_sign": "+"})
            checks(f"{M} joint tool Maya Z+ -> scene", (scj["secondary_world"], scj["secondary_sign"]) == (("Y", "-") if mode else ("Z", "+")))
            sw = ow._BY_KEY["deform_shrink_wrap"].to_scene({"along_x": False, "along_y": True, "along_z": False})
            checks(f"{M} shrinkwrap along Y", sw["along_z"] == mode and sw["along_y"] == (not mode))
            edit = ow._BY_KEY.get("duplicate_special_maya") or ow._BY_KEY.get("duplicate_special")
            if edit:
                checks(f"{M} duplicate special untouched", edit.yup_axes is None and all(f.old is None for f in edit.fields))
            # planar
            checks(f"{M} planar Y normal", close(me.AXIS_NORMALS['Y'], (0, 0, 1) if mode else (0, -1, 0)))
            # mirror
            checks(f"{M} mirror Z", mm.mirror_axis("Z") == ((1, -1.0) if mode else (2, 1.0)))
            p, dd = mm.mirror_plane(ob, "Z", 'WORLD', 2.0, 'POSITIVE')
            checks(f"{M} mirror Z positive dir", close(dd, (0, -1, 0) if mode else (0, 0, 1)))
            # symmetry
            checks(f"{M} symmetry Y", sym.blender_index("Y") == (2 if mode else 1) and sym.shown_axis(2) == ("Y" if mode else "Z"))
            # prim history scene view
            v = {"axisX": 0.0, "axisY": 1.0, "axisZ": 0.0}
            checks(f"{M} prim to_scene", ph.to_scene(v)["axisY"] == (1.0 if mode else 0.0))
            # reorder
            ob.rotation_euler = (0.3, 0.2, 0.1)
            bpy.context.view_layer.update(); m0 = ob.matrix_world.copy()
            mod.reorder_rotation([ob], 'YZX')
            bpy.context.view_layer.update()
            checks(f"{M} reorder yzx -> {ob.rotation_mode}", ob.rotation_mode == ('ZYX' if mode else 'YZX'))
            checks(f"{M} reorder keeps orientation", all(close(a, b) for a, b in zip(ob.matrix_world, m0)))
            # align objects min on Maya Z
            bpy.ops.object.select_all(action='DESELECT')
            a = create.create(ctx, 'CUBE'); b = create.create(ctx, 'CUBE')
            a.location = (0, 0, 0); b.location = (0, 4, 0)
            a.select_set(True); b.select_set(True)
            bpy.context.view_layer.update()
            sn.align_objects(bpy.context, (False, False, True), 'MIN')
            bpy.context.view_layer.update()
            if mode:
                checks(f"{M} align Maya z min (= Blender -y max)", abs(a.location.y - b.location.y) < 1e-5 and abs(a.location.y - 2.0) < 1e-5)
            else:
                checks(f"{M} align z min", abs(a.location.z - b.location.z) < 1e-5 and abs(a.location.y) < 1e-6)
            checks(f"{M} shown_label Z+", sa.shown_label("Z+") == ("Y+" if mode else "Z+") and sa.shown_label("XZ") == ("XY" if mode else "XZ"))

    finally:
        kit.set_up_axis('Y')
    checks.done()
