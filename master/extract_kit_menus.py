import bpy, json, sys
bpy.ops.preferences.addon_enable(module="bl_ext.user_default.allset")
from bl_ext.user_default.allset.ui import menu_data, menu_map, notices
out_path = sys.argv[sys.argv.index("--") + 1]
set_names = {sid: label for sid, label, _menus in menu_data.MENU_SETS}
menu_set_of = {}
for sid, label, menus in menu_data.MENU_SETS:
    for m in menus:
        menu_set_of.setdefault(m, []).append(label)
opt = set(getattr(menu_data, "OPTION_BOXES", ()))
rows, seen = [], set()
def walk(menu_id, prefix, items, section):
    for it in items:
        if it[0] == "-":
            section = it[1] if len(it) > 1 else ""
            continue
        label = it[0]
        path = f"{prefix}/{label}"
        children = it[1] if len(it) > 1 and isinstance(it[1], list) else None
        if children:
            walk(menu_id, path, children, "")
            continue
        if path in seen:
            continue
        seen.add(path)
        spec = menu_map.spec(path)
        hidden = path in getattr(menu_map, "HIDE", ())
        note = notices.greyed_notice(path) if spec is None else None
        status = "runs" if spec is not None else ("hidden" if hidden else ("greyed-noted" if note else "greyed"))
        rows.append({
            "path": path, "menu": prefix.split("/")[0], "menu_set": "/".join(menu_set_of.get(menu_id, [])),
            "section": section, "option_box": path in opt, "kit_status": status,
            "kit_action": (spec[0] + ":" + spec[1]) if spec else "",
            "note": (" — ".join(x for x in note if x) if isinstance(note, tuple) else (note or "")),
        })
for mid, (label, mset, src, items) in menu_data.MENUS.items():
    walk(mid, label, items, "")
json.dump(rows, open(out_path, "w"), indent=0, ensure_ascii=False)
from collections import Counter
print("ROWS", len(rows), Counter(r["kit_status"] for r in rows))
