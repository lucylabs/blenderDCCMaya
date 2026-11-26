import bpy, json, sys
from collections import Counter
bpy.ops.preferences.addon_enable(module="bl_ext.user_default.allset")
from bl_ext.user_default.allset.ui import editor_menu_data as emd, editor_menu_map as emm, notices
from bl_ext.user_default.allset.keymap import hotkey_rows
out = sys.argv[sys.argv.index("--") + 1]
rows = []
for editor, menus in emd.EDITORS.items():
    seen = Counter()
    def walk(prefix, items, section):
        for it in items:
            if it[0] == "-":
                section = it[1] if len(it) > 1 else ""; continue
            label = it[0]
            path = f"{prefix}/{label}"
            seen[path] += 1
            if seen[path] > 1:
                path += f" #{seen[path]}"
            kids = it[1] if len(it) > 1 and isinstance(it[1], list) else None
            if kids:
                walk(path, kids, ""); continue
            action = emm.MAP.get(path)
            note = notices.greyed_notice(path) if action is None else None
            rows.append({"path": path, "menu": editor, "menu_set": "Editor menus", "section": section,
                         "option_box": False,
                         "kit_status": "runs" if action is not None else ("greyed-noted" if note else "greyed"),
                         "kit_action": "", "note": (" — ".join(x for x in note if x) if isinstance(note, tuple) else (note or ""))})
    for title, items in menus:
        walk(f"{editor}/{title}", items, "")
hk = []
for r in hotkey_rows.build_rows("linux") if "linux" in hotkey_rows.build_rows.__code__.co_varnames or True else []:
    d = r if isinstance(r, dict) else getattr(r, "__dict__", {})
    hk.append({k: (v if isinstance(v, (str, int, float, bool, type(None))) else str(v)) for k, v in d.items()})
json.dump({"editor_items": rows, "hotkeys": hk}, open(out, "w"), indent=0, ensure_ascii=False)
print("EDITOR", len(rows), Counter(r["kit_status"] for r in rows))
print("HOTKEYS", len(hk), Counter(h.get("status") for h in hk) if hk else "-", list(hk[0].keys()) if hk else "")
