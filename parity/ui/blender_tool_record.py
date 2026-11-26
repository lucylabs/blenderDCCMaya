"""Runs inside headless Blender with the kit (Maya mode, Up Axis Y, Maya Units, like blender_ui_record.py): for every
tool target (a Maya menu item / option box that starts a tool), run the kit's menu item with a selected polygon
sphere and record what the kit's Tool Settings then show: the active tool, the kit's Tool Settings dock
(ui/tool_settings.ALLSET_PT_tool_settings) and every 3D View panel of the Tool category that polls, drawn into a
recording layout (labels, property rows with their label / value, operator buttons), plus the operator a modal tool
runs with its properties.

    blender -b --factory-startup --python parity/ui/blender_tool_record.py -- <targets.json> <out.json>
"""

import json
import os
import sys
import traceback
from importlib import import_module

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blender_ui_record as bur  # noqa: E402  (setup, _js, op_props)

MODULE = bur.MODULE


class Rec:
    """A stand-in UILayout recording labels, property rows and operator buttons in draw order."""

    def __init__(self, log, enabled=True):
        object.__setattr__(self, "log", log)
        object.__setattr__(self, "enabled", enabled)
        object.__setattr__(self, "active", True)

    def __setattr__(self, name, value):
        object.__setattr__(self, name, value)

    def _child(self, *a, **k):
        return Rec(self.log, self.enabled)

    def __getattr__(self, name):
        if name in ("row", "column", "split", "box", "column_flow", "grid_flow"):
            return self._child
        if name == "panel" or name == "panel_prop":
            def panel(*a, **k):
                self.log.append({"t": "panel", "text": str(a[0]) if a else ""})
                return Rec(self.log, self.enabled), Rec(self.log, self.enabled)
            return panel
        if name == "label":
            def label(text="", **k):
                if text:
                    self.log.append({"t": "label", "text": text, "en": bool(self.enabled and self.active)})
            return label
        if name in ("prop", "prop_enum", "prop_menu_enum", "props_enum", "prop_tabs_enum"):
            def prop(data=None, prop_name="", *a, **k):
                d = {"t": "prop", "en": bool(self.enabled and self.active)}
                try:
                    rna = data.bl_rna.properties[prop_name]
                    d.update(owner=data.bl_rna.identifier, id=prop_name, name=rna.name, type=rna.type)
                    v = getattr(data, prop_name)
                    d["value"] = bur._js(v)
                    if rna.type == 'ENUM':
                        d["items"] = [i.name for i in rna.enum_items]
                        if not rna.is_enum_flag:
                            d["value"] = next((i.name for i in rna.enum_items if i.identifier == v), v)
                except Exception:
                    d.update(id=prop_name)
                if "text" in k:
                    d["text"] = k["text"]
                self.log.append(d)
            return prop
        if name == "operator":
            def op(idname="", **k):
                self.log.append({"t": "op", "op": idname, "text": k.get("text"),
                                 "en": bool(self.enabled and self.active)})
                return type("Props", (), {})()
            return op
        if name in ("menu", "popover"):
            def menu(*a, **k):
                self.log.append({"t": name, "id": a[0] if a else "", "text": k.get("text")})
            return menu
        if name == "template_ID":
            return lambda *a, **k: None
        return lambda *a, **k: None


def view3d():
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                region = next(r for r in area.regions if r.type == 'WINDOW')
                return win, area, region
    return None, None, None


def scene():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    bpy.ops.mesh.primitive_uv_sphere_add()
    ob = bpy.context.active_object
    ob.name = "probeSphere"
    ob.select_set(True)


def tool_panels():
    out = []
    for cls in bpy.types.Panel.__subclasses__():
        if getattr(cls, "bl_space_type", None) != 'VIEW_3D' or getattr(cls, "bl_category", "") != "Tool":
            continue
        if getattr(cls, "bl_parent_id", "") or cls.__name__.startswith("WORKSPACE_"):
            continue
        out.append(cls)
    return out


# Blender shows a panel with bl_context only in that mode
MODE_CONTEXT = {'OBJECT': "objectmode", 'EDIT_MESH': "mesh_edit", 'SCULPT': "sculpt_mode",
                'PAINT_WEIGHT': "weightpaint", 'PAINT_VERTEX': "vertexpaint", 'PAINT_TEXTURE': "imagepaint",
                'EDIT_ARMATURE': "armature_edit", 'POSE': "posemode", 'EDIT_CURVE': "curve_edit",
                'EDIT_SURFACE': "surface_edit", 'EDIT_LATTICE': "lattice_edit", 'PARTICLE': "particlemode",
                'EDIT_CURVES': "curves_edit", 'SCULPT_CURVES': "curves_sculpt"}


class _Self:
    """``self`` of a panel's draw: its layout plus the panel class's methods (mixins such as UnifiedPaintPanel)."""

    def __init__(self, cls, layout):
        self._cls, self.layout, self.is_popover, self.bl_space_type = cls, layout, False, 'VIEW_3D'

    def __getattr__(self, name):
        import inspect
        import types
        raw = next((k.__dict__[name] for k in self._cls.__mro__ if name in k.__dict__), None)
        v = getattr(self._cls, name)
        if isinstance(raw, (staticmethod, classmethod)) or not isinstance(v, types.FunctionType):
            return v
        return types.MethodType(v, self) if inspect.isfunction(v) else v


def draw_panel(cls, ctx, log):
    want = getattr(cls, "bl_context", "").lstrip(".")
    ok = {MODE_CONTEXT.get(ctx.mode, "")}
    if ctx.mode in ('SCULPT', 'PAINT_WEIGHT', 'PAINT_VERTEX', 'PAINT_TEXTURE'):
        ok.add("paint_common")
    if want and want not in ok:
        return False
    try:
        if hasattr(cls, "poll") and not cls.poll(ctx):
            return False
    except Exception:
        return False
    rec = Rec(log)
    me = _Self(cls, rec)
    log.append({"t": "panel", "text": getattr(cls, "bl_label", cls.__name__), "cls": cls.__name__})
    try:
        cls.draw(me, ctx)
    except Exception as ex:
        log.append({"t": "error", "text": "%s: %s" % (cls.__name__, ex)})
    # child panels
    for sub in bpy.types.Panel.__subclasses__():
        if getattr(sub, "bl_parent_id", "") == cls.__name__:
            draw_panel(sub, ctx, log)
    return True


def record(path, kind):
    rec = {"path": path, "kind": kind}
    scene()
    win, area, region = view3d()
    mmap = import_module(MODULE + ".ui.menu_map")
    s = mmap.spec(path)
    rec["action"] = [s[0], s[1], bur._js(s[2])] if s else None
    if s is None:
        rec["status"] = "unmapped"
        return rec
    with bpy.context.temp_override(window=win, area=area, region=region):
        try:
            if kind == "option":
                bpy.ops.allset.menu_option_box('EXEC_DEFAULT', item=path)
            else:
                bpy.ops.allset.menu_item('EXEC_DEFAULT', item=path)
        except Exception as ex:
            rec["run_error"] = str(ex).strip().splitlines()[-1][:200] if str(ex).strip() else repr(ex)
        ctx = bpy.context
        tsu = import_module(MODULE + ".ui.tool_settings_uirest")
        tsu.forget()        # the click tool of an earlier target isn't running any more
        if s[0] in ("op", "v3d") and s[1] in tsu.OP_TOOLS:
            # a kit click tool: -b has no event, so Blender ran its execute (no clicks: cancelled) instead of the
            # invoke that, in the GUI, starts it and makes it the current tool (tool_settings_uirest.load)
            tsu.make_current(s[1], ctx)
        tool = ctx.workspace.tools.from_space_view3d_mode(ctx.mode, create=False)
        rec["mode"] = ctx.mode
        rec["tool"] = tool.idname if tool else None
        ts = import_module(MODULE + ".ui.tool_settings")
        try:
            rec["tool_label"] = ts.tool_label(ctx, tool) if tool else None
        except Exception:
            rec["tool_label"] = None
        log = []
        # the kit's Tool Settings dock (a Properties editor on its Tool tab, ui/tool_dock.py): ALLSET_PT_tool_settings
        # polls only there, so its draw_dock is drawn directly; Blender's Tool panels follow unless the dock's Maya
        # sections replace them (ui/dock_tabs.py, tool_settings.has_maya_sections)
        maya_sections = False
        if tool is not None:
            log.append({"t": "panel", "text": "Tool Settings", "cls": "ALLSET_PT_tool_settings"})
            try:
                ts.draw_dock(Rec(log), ctx)
                maya_sections = bool(ts.has_maya_sections(ctx))
            except Exception as ex:
                log.append({"t": "error", "text": "draw_dock: %s" % ex})
        for cls in tool_panels() if not maya_sections else ():
            if cls.__name__ == "ALLSET_PT_tool_settings":
                continue
            draw_panel(cls, ctx, log)
        rec["settings"] = log
        if s[0] in ("op", "v3d"):
            rec["operator"] = bur.op_props(s[1])
    rec["status"] = "ok"
    return rec


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    targets = json.load(open(argv[0]))
    bur.setup()
    out = []
    for t in targets:
        try:
            out.append(record(t["path"], t["kind"]))
        except Exception:
            out.append({"path": t["path"], "kind": t["kind"], "error": traceback.format_exc()[-600:]})
        try:
            with bpy.context.temp_override(window=view3d()[0], area=view3d()[1], region=view3d()[2]):
                bpy.ops.wm.tool_set_by_id(name="builtin.select_box")
        except Exception:
            pass
    with open(argv[1], "w") as f:
        json.dump(out, f, indent=0)


try:
    main()
except Exception:
    traceback.print_exc()
    sys.exit(1)
