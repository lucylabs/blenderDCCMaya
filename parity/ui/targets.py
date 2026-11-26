#!/usr/bin/env python3
"""Build parity/ui/targets.json: what the UI layer opens in GUI Maya and in the kit.

- every main-menu option box of Maya 2027 (master/maya2027_ui.json, option_box True), kind "option";
- every main-menu item the coverage batches list as "Not scriptable" (parity/report_batch19.md: opens a window,
  editor or interactive tool), kind "item".
Items that would leave the session, launch another program, open a web page or change the user's workspace /
preferences are left out with a reason (SKIP). Editor-menu items (Graph Editor/..., UV Editor/...) are not main-menu
items: listed in targets_editor.json for the record only.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent.parent
MAIN = {"File", "Edit", "Create", "Select", "Modify", "Display", "Windows", "Mesh", "Edit Mesh", "Mesh Tools",
        "Mesh Display", "Curves", "Surfaces", "Deform", "UV", "Generate", "Cache", "Skeleton", "Skin", "Constrain",
        "Control", "Key", "Playback", "Audio", "Visualize", "Lighting/Shading", "Texturing", "Render", "Toon",
        "Stereo", "nParticles", "Fluids", "nCloth", "nHair", "nConstraint", "nCache", "Fields/Solvers", "Effects",
        "Bifrost Fluids", "MASH", "Arnold", "Help"}
SKIP = [
    (r"^Help/", "opens help / web pages"),
    (r"^File/(Exit|Save Preferences|Recent|Send To|View Image|View Sequence|Open Scene|Import|Export|Game Exporter)",
     "file dialog, another program or leaves the session"),
    (r"^Windows/Workspaces/", "changes the workspace layout (saved with the preferences)"),
    (r"^Windows/Settings/Preferences/(Plug-in Manager|Preferences|Hotkey Editor|Marking Menu Editor|Shelf Editor|"
     r"Tool Settings Editor|Color Settings)$", None),   # allowed (windows); kept for clarity
    (r"Playblast$|^Render/Render Sequence|^Render/Batch Render|^Render/IPR", "renders / launches a viewer"),
    (r"Bifrost|^MASH/|^Arnold/|Unity|Unreal|Substance|XGen|Muscle", "plug-in not loaded"),
]


def skip_reason(path):
    for rx, why in SKIP:
        if why and re.search(rx, path):
            return why
    return None


def main():
    ui = json.load(open(PROJ / "master" / "maya2027_ui.json"))
    targets, skipped, seen = [], [], set()

    def add(path, kind, why_from):
        if (path, kind) in seen:
            return
        seen.add((path, kind))
        why = skip_reason(path)
        if why:
            skipped.append({"path": path, "kind": kind, "reason": why})
        else:
            targets.append({"path": path, "kind": kind, "from": why_from})

    for ms, rows in ui["menu_sets"].items():
        for r in rows:
            if r["option_box"]:
                add(r["path"], "option", "option box")
    text = (PROJ / "parity" / "report_batch19.md").read_text()
    ns = text.split("## Not scriptable")[1].split("## Plug-ins skipped")[0]
    editor = []
    for path, why in re.findall(r"^- (.+?): (.+)$", ns, re.M):
        if path.split("/")[0] in MAIN:
            add(path, "item", why)
        else:
            editor.append({"path": path, "reason": why})
    (HERE / "targets.json").write_text(json.dumps(targets, indent=0))
    (HERE / "targets_skipped.json").write_text(json.dumps(skipped, indent=0))
    (HERE / "targets_editor.json").write_text(json.dumps(editor, indent=0))
    print(len(targets), "targets,", len(skipped), "skipped,", len(editor), "editor items")


if __name__ == "__main__":
    main()
