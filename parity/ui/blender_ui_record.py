"""Runs inside headless Blender with the kit (Maya mode, Up Axis Y, Maya Units, as parity/blender_child.py sets up):
for every target of targets.json, record what the kit's menu item / option box opens: its option window (title,
command button, fields with labels / defaults / choices, the greyed "Not in Blender" lines), the operator whose
settings it shows (Adjust Last Operation / its own dialog), the tool it starts, or nothing (unmapped).

    blender -b --factory-startup --python parity/ui/blender_ui_record.py -- <targets.json> <out.json>
"""

import json
import os
import sys
import traceback
from importlib import import_module

HERE = os.path.dirname(os.path.abspath(__file__))

import bpy  # noqa: E402

MODULE = "bl_ext.user_default.allset"


def setup():
    """parity/blender_child.py's session: extension on, Up Axis Y, Maya mode, Maya Units, empty scene."""
    bpy.ops.preferences.addon_enable(module=MODULE)
    prefs = bpy.context.preferences.addons[MODULE].preferences
    prefs.display_up_axis = 'Y'
    import_module(MODULE + ".preferences").apply_up_axis(prefs)
    import_module(MODULE + ".switch").set_mode(True, layout=False)
    prefs.maya_units = True
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    return prefs


def _js(v):
    if isinstance(v, (list, tuple)) or type(v).__name__ in ("bpy_prop_array", "Vector", "Color", "Euler"):
        return [_js(x) for x in v]
    if isinstance(v, set):
        return sorted(v)
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    return str(v)


def op_props(op_id):
    mod, name = op_id.split(".")
    try:
        rna = getattr(getattr(bpy.ops, mod), name).get_rna_type()
    except (AttributeError, KeyError):
        return None
    props = []
    for p in rna.properties:
        if p.identifier == "rna_type" or p.is_hidden:
            continue
        d = {"id": p.identifier, "label": p.name, "type": p.type}
        if p.type == 'ENUM':
            d["items"] = [i.name for i in p.enum_items]
            d["default"] = (sorted(p.default_flag) if p.is_enum_flag else
                            next((i.name for i in p.enum_items if i.identifier == p.default), p.default))
        elif p.type in ('FLOAT', 'INT', 'BOOLEAN'):
            d["default"] = _js(p.default_array) if getattr(p, "is_array", False) and p.array_length > 0 else p.default
        elif p.type == 'STRING':
            d["default"] = p.default
        props.append(d)
    return {"op": op_id, "title": rna.name, "props": props}


def kit_path(path, mmap):
    """The kit's label path of a Maya menu path: a submenu whose label is also an item of the same menu is
    ``<label>#2`` in the kit's menu data (Deform/Blend Shape#2/Add, Deform/Wire#2/Remove)."""
    if mmap.spec(path) is not None:
        return path
    parts = path.split("/")
    for i in range(len(parts) - 1):
        alt = "/".join(parts[:i] + [parts[i] + "#2"] + parts[i + 1:])
        if mmap.spec(alt) is not None:
            return alt
    return path


def record(t, ow, mob, mmap):
    path = kit_path(t["path"], mmap)
    s = mmap.spec(path)
    rec = {"path": t["path"], "kind": t["kind"], "mapped": s is not None}
    if path != t["path"]:
        rec["kit_path"] = path
    if s is None:
        return rec
    rec["action"] = [s[0], s[1], _js(s[2])]
    if t["kind"] == "option":
        rec["box"] = mob.option_kind(path)
        w = ow.find_path(path)
        if w is not None:
            shown = w.defaults()          # the defaults as the window shows them (Y-up display: Maya axes)
            rec["window"] = {
                "key": w.key, "title": w.title, "command": w.action, "apply": w.apply_text,
                "fields": [{"name": f.name, "label": f.label, "text": f.text, "kind": f.kind,
                            "default": _js(shown.get(f.name, f.default)), "items": _js(f.items)} for f in w.fields],
                "missing": list(w.missing)}
        elif rec["box"] == "generic":
            label = path.rsplit("/", 1)[-1].rstrip(".").split("#")[0]
            rec["window"] = {"title": "%s Options" % label, "command": label, "fields": [], "generic": True}
        elif rec["box"] in ("redo", "dialog") and s[0] == "op":
            rec["operator"] = op_props(s[1])
        elif s[0] in ("op", "v3d"):
            o = op_props(s[1])
            if o:
                rec["operator"] = o
    elif s[0] in ("op", "v3d"):
        o = op_props(s[1])
        rec["operator"] = o if o else {"op": s[1], "missing": True}
    if s[0] == "tool":
        rec["tool"] = {"id": s[1], "props": _js(s[2]), **tool_info(s[1])}
    elif s[0] == "op" and s[1] == "wm.tool_set_by_id" and s[2].get("name"):
        # a menu item that picks an editor's tool (UV Editor Tools menu): the tool it starts, by its label
        space = s[2].get("space_type", "VIEW_3D")
        info = tool_info(s[2]["name"], space)
        if info.get("label"):
            rec["tool"] = {"id": s[2]["name"], "props": {}, "space_type": space, **info}
    return rec


def tool_info(idname, space_type='VIEW_3D'):
    """The kit / Blender tool's label and its settings (the tool's keymap operator properties shown in Tool
    Settings), from the tool system of ``space_type`` (the 3D View's by default)."""
    try:
        from bl_ui.space_toolsystem_common import ToolSelectPanelHelper
        cls = ToolSelectPanelHelper._tool_class_from_space_type(space_type)
        for mode, tools in cls._tools.items():
            for item in cls._tools_flatten(tools):
                if item is not None and not callable(item) and getattr(item, "idname", None) == idname:
                    return {"label": item.label, "mode": mode}
    except Exception as ex:
        return {"label_error": repr(ex)}
    return {}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    targets = json.load(open(argv[0]))
    setup()
    ow = import_module(MODULE + ".operators.option_windows")
    mob = import_module(MODULE + ".ui.menu_option_box")
    mmap = import_module(MODULE + ".ui.menu_map")
    out = []
    for t in targets:
        try:
            out.append(record(t, ow, mob, mmap))
        except Exception:
            out.append({"path": t["path"], "kind": t["kind"], "error": traceback.format_exc()[-500:]})
    with open(argv[1], "w") as f:
        json.dump(out, f, indent=0)


if __name__ == "__main__":       # blender_tool_record.py imports the helpers above
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
