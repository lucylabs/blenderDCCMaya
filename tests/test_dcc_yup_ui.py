"""DCC Workflows fork, Y-up display: Graph Editor names / colours / order, curve colour rules, Channel Box slider
axes, Rotate Order menu, constraint channels, Attribute Editor fields and rows, character sets, driven keys and
joint Translate. Each case is checked with Up Axis 'Y' (Maya axes) and 'Z' (upstream). Opts in to Y-up."""

import types
from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'


def M(name):
    return import_module(kit.MODULE + "." + name)


ax = M("axis_display")
cbk = M("ui.cb_keys")
cbv = M("ui.cb_values")
gc = M("ui.graph_channels")
sl = M("ui.cb_slider")
ae = M("ui.ae_rows")
cbi = M("ui.cb_inputs")
af = M("ui.attribute_fields")
cs = M("operators.character_sets")
dkc = M("operators.driven_key_channels")
je = M("operators.joint_edit")
gm = M("operators.graph_menu_198")


def _prefs():
    return bpy.context.preferences.addons[kit.MODULE].preferences


def close(a, b, e=1e-5):
    return all(abs(x - y) < e for x, y in zip(a, b))


class _Layout:
    def __init__(self):
        self.calls = []

    def row(self, align=False):
        return self

    def prop(self, owner, ident, text=None):
        self.calls.append((ident, text))

    def operator(self, *a, **k):
        return types.SimpleNamespace()


def _object():
    scene = bpy.context.scene
    ob = bpy.data.objects.new("o", None)
    scene.collection.objects.link(ob)
    ob.location = (1, 2, 3)
    ob.rotation_mode = 'XYZ'
    ob.keyframe_insert("location")
    ob.rotation_euler = (0, 0, 0)
    ob.scale = (1, 1, 1)
    bpy.context.view_layer.update()
    return ob


def _fc(ob, idx):
    return next(c for c in M("compat").id_fcurves(ob) if c.data_path == "location" and c.array_index == idx)


def test_channels_both_axes():
    ae.register()
    checks = kit.Checks()
    ob = _object()
    try:
        for up in ('Y', 'Z'):
            kit.set_up_axis(up)
            yup = up == 'Y'
            checks(f"{up} on", ax.on() == yup)
            f = lambda i: types.SimpleNamespace(data_path="location", array_index=i)  # noqa: E731
            checks(f"{up} label loc1", gc.attr_label(f(1)) == ("Translate Z" if yup else "Translate Y"))
            checks(f"{up} label loc2", gc.attr_label(f(2)) == ("Translate Y" if yup else "Translate Z"))
            checks(f"{up} label rot1", gc.attr_label(types.SimpleNamespace(data_path="rotation_euler", array_index=1))
                   == ("Rotate Z" if yup else "Rotate Y"))
            checks(f"{up} label bone", gc.attr_label(
                types.SimpleNamespace(data_path='pose.bones["a"].location', array_index=1)) == "Translate Y")
            checks(f"{up} colour loc1", gc.attr_color(f(1)) == gc.AXIS_COLOR[2 if yup else 1])
            order = gc.maya_order([f(2), f(1), f(0)])
            checks(f"{up} order", [c.array_index for c in order] == ([0, 2, 1] if yup else [0, 1, 2]))
            ob[cbk.HIDDEN_PROP] = "tz"
            kinds = gc.curve_kinds(ob, types.SimpleNamespace(data_path="location", array_index=1,
                                                              id_data=bpy.data.actions[0]), driver=False)
            checks(f"{up} hidden kinds", ("hidden" in kinds) == yup)
            del ob[cbk.HIDDEN_PROP]
            fc = _fc(ob, 1)
            gc.reset_curve_color(fc)
            checks(f"{up} reset colour", fc.color_mode == ('CUSTOM' if yup else 'AUTO_RGB'))
            fc0 = _fc(ob, 0)
            gc.reset_curve_color(fc0)
            checks(f"{up} reset colour x", fc0.color_mode == 'AUTO_RGB')
            _o, d = sl.node_axes(ob, "tz")
            checks(f"{up} slider tz", close(d, (0, -1, 0) if yup else (0, 0, 1)))
            _o, d = sl.node_axes(ob, "ty")
            checks(f"{up} slider ty", close(d, (0, 0, 1) if yup else (0, 1, 0)))
            bpy.context.view_layer.objects.active = ob
            ob.select_set(True)
            with bpy.context.temp_override(active_object=ob, selected_objects=[ob], object=ob):
                bpy.ops.allset.cb_rotate_order(order='XYZ')
            checks(f"{up} rotate order op", ob.rotation_mode == ('XZY' if yup else 'XYZ'))
            ob.rotation_mode = 'XYZ'
            c = ob.constraints.new('COPY_LOCATION')
            c.use_x, c.use_y, c.use_z = False, True, False
            checks(f"{up} constrained", cbi.constrained_keys(ob) == ({"tz"} if yup else {"ty"}))
            ob.constraints.remove(c)
            nf = af.NumericField(ob, *cbk.channel_path("tz", ob)[:2], cbk.channel_sign("tz", ob))
            checks(f"{up} numeric read", abs(nf.read() - cbv.get_value(ob, "tz")) < 1e-6)
            nf.write(5.0)
            checks(f"{up} numeric write", abs(cbv.get_value(ob, "tz") - 5.0) < 1e-6)
            ob.location = (1, 2, 3)
            checks(f"{up} channel_key_of", cs.channel_key_of("location", 1) == ("tz" if yup else "ty"))
            checks(f"{up} chan idx", dkc.chan(ob, "tz").index == (1 if yup else 2))
            checks(f"{up} shown_value", abs(dkc.shown_value(ob, "tz") - cbv.get_value(ob, "tz")) < 1e-6)
            checks(f"{up} yup_attr", ae.yup_attr(ob, "delta_location")
                   == ("allset_yup_pivot_offset" if yup else "delta_location"))
    finally:
        kit.set_up_axis('Y')
        ae.unregister()
    checks.done()


def test_attribute_editor_yup_props():
    ae.register()
    checks = kit.Checks()
    ob = _object()
    try:
        checks("translate", close(ob.allset_yup_translate, (1, 3, -2)))
        ob.allset_yup_translate = (4, 5, 6)
        checks("translate set", close(ob.location, (4, -6, 5)))
        ob.location = (1, 2, 3)
        ob.scale = (1, 2, 3)
        checks("scale", close(ob.allset_yup_scale, (1, 3, 2)))
        ob.scale = (1, 1, 1)
        ob.rotation_mode = 'XZY'
        checks("order get", ob.allset_yup_rotate_order == 'XYZ')
        ob.allset_yup_rotate_order = 'ZYX'
        checks("order set", ob.rotation_mode == 'YZX')
        ob.allset_yup_rotate_order = 'QUATERNION'
        checks("order quat", ob.rotation_mode == 'QUATERNION')
        ob.rotation_mode = 'XYZ'
        lc = ob.constraints.new('LIMIT_LOCATION')
        lc.use_min_y, lc.min_y, lc.max_y = True, -1.0, 2.0
        checks("limit max_z", abs(ob.allset_yup_limit_t_max_z - 1.0) < 1e-6
               and abs(ob.allset_yup_limit_t_min_z + 2.0) < 1e-6)
        checks("limit use_max_z", ob.allset_yup_limit_t_use_max_z and not ob.allset_yup_limit_t_use_min_z)
        ob.allset_yup_limit_t_min_z = -5.0
        checks("limit set", abs(lc.max_y - 5.0) < 1e-6)
        lay = _Layout()
        ae.draw_limit(lay, bpy.context, ob, 'LIMIT_LOCATION')
        checks("limit rows", lay.calls[4] == ("use_min_z", "Minimum Y")
               and lay.calls[8][0] == "allset_yup_limit_t_use_min_z")
        ob.constraints.remove(lc)
        rc = ob.constraints.new('LIMIT_ROTATION')
        lay = _Layout()
        ae.draw_limit(lay, bpy.context, ob, 'LIMIT_ROTATION')
        checks("rot limit rows", lay.calls[6] == ("use_limit_y", "Limit Z")
               and lay.calls[7][0] == "allset_yup_limit_r_min_z")
        kit.set_up_axis('Z')
        lay = _Layout()
        ae.draw_limit(lay, bpy.context, ob, 'LIMIT_ROTATION')
        checks("Z rot limit rows", [c[0] for c in lay.calls] == ["use_limit_x", "min_x", "max_x", "use_limit_y",
                                                                  "min_y", "max_y", "use_limit_z", "min_z", "max_z"]
               and all(c[1] is None for c in lay.calls))
        ob.constraints.remove(rc)
    finally:
        kit.set_up_axis('Y')
        ae.unregister()
    checks.done()


def test_colour_rules_apply_to_yup_auto_colour():
    """A Y-up automatic CUSTOM colour (location[1] drawn as Translate Z) is not a user colour: rules still apply,
    and removing the rule restores the automatic colour. A real user colour is kept."""
    ob = _object()
    fc1, fc2 = _fc(ob, 1), _fc(ob, 2)
    gc.reset_curve_color(fc1)
    assert fc1.color_mode == 'CUSTOM' and gc.is_auto_custom(fc1)
    fc2.color_mode = 'CUSTOM'
    fc2.color = (0.5, 0.25, 0.75)                       # the user's own colour
    want = (0.9, 0.1, 0.9)
    act = ob.animation_data.action
    gm.apply_rules([("translateZ", want), ("translateY", want)], [act])
    assert close(fc1.color, want), tuple(fc1.color)
    assert close(fc2.color, (0.5, 0.25, 0.75)), tuple(fc2.color)
    gm.apply_rules([], [act])
    assert fc1.color_mode == 'CUSTOM' and gc.is_auto_custom(fc1), (fc1.color_mode, tuple(fc1.color))
    assert close(fc2.color, (0.5, 0.25, 0.75))


def test_joint_translate():
    scene = bpy.context.scene
    checks = kit.Checks()
    arm = bpy.data.armatures.new("a")
    aob = bpy.data.objects.new("a", arm)
    scene.collection.objects.link(aob)
    bpy.context.view_layer.objects.active = aob
    aob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    try:
        b = arm.edit_bones.new("root")
        b.head, b.tail = (1, 2, 3), (1, 2, 4)
        c2 = arm.edit_bones.new("kid")
        c2.head, c2.tail = (1, 2, 4), (1, 2, 5)
        c2.parent = b
        arm.edit_bones.active = b
        for up in ('Y', 'Z'):
            kit.set_up_axis(up)
            checks(f"{up} root shown", close(je.shown_translate(b), (1, 3, -2) if up == 'Y' else (1, 2, 3)))
            checks(f"{up} kid", close(je.shown_translate(c2), list(je.joint_translate(c2))))
        kit.set_up_axis('Y')
        bpy.ops.object.mode_set(mode='POSE')
        for up in ('Y', 'Z'):
            kit.set_up_axis(up)
            checks(f"{up} bone label", gc.attr_label(
                types.SimpleNamespace(data_path='pose.bones["root"].location', array_index=1)) == "Translate Y")
    finally:
        kit.set_up_axis('Y')
        bpy.ops.object.mode_set(mode='OBJECT')
    checks.done()
