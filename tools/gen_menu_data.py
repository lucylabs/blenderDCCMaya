# SPDX-License-Identifier: GPL-3.0-or-later
"""Regenerate src/allset/ui/menu_data.py (Maya main menus) from a live Maya UI dump.

    python3 tools/gen_menu_data.py DUMP.json [--check]

DUMP.json is written by a script run inside GUI Maya through its public ``maya.cmds`` API (menu labels, divider
labels and option boxes of every main menu in each menu set: ``{"maya": "2027", "menu_sets": {set: [{"path",
"section", "option_box", "menu_set"}]}}``). The dump only lists leaves and divider *labels*, so the current
menu_data.py is the base and the dump is merged into it, menu by menu and submenu by submenu:

- items in both keep the kit's place; their section labels and option boxes come from the dump;
- new dump items are inserted where Maya has them, with Maya's section dividers;
- kit items the dump lacks are kept: plug-in menus that were not loaded (Bifrost, USD, Game Exporter, Send To
  Unity/Unreal ...) and run-time submenus. A kit leaf whose dump entry has children (Recent Files, Workspaces,
  Test Resolution ...) stays a leaf: the kit builds those lists at run time (ui/menu_map.py MAP "menu");
- blank dividers between items of one unlabelled section can't be seen in the dump: the kit's are kept.

``--check`` only prints what would change.
"""

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "allset" / "ui" / "menu_data.py"

# kit menus that are new in the dump: name -> (label, kit menu set, dump menu set)
NEW_MENUS = {"mainMashMenu": ("MASH", "animationMenuSet", "animationMenuSet")}
# Maya renamed these items: kit label path -> new label
RENAMES = {"Windows/Animation Editors/Camera Sequencer": "Sequencer"}
# the kit keeps its own label in Maya's place: dump label path -> kit label
ALIASES = {"Help/Autodesk App Store": "Blender Extensions"}
# run-time labels in the dump -> the static label
RUNTIME_LABELS = ((re.compile(r'^(Undo|Redo) ".*'), r"\1"),)
# kit leaves whose dump children are a fixed list: they become static submenus
EXPAND = {"Windows/UI Elements", "Windows/Settings/Preferences"}
# kit submenus Maya fills at run time (the dump saw one state of them): kept as they are
KEEP = {"Lighting/Shading/Assign New Material"}
# labels with a "/" in them (filled from the kit's menu data)
SLASH_LABELS = set()


def load_menu_data(path):
    ns = {}
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), ns)
    return ns["MENU_SETS"], ns["MENUS"], ns["OPTION_BOXES"]


class Node:
    __slots__ = ("label", "section", "box", "kids")

    def __init__(self, label, section=None, box=False):
        self.label, self.section, self.box, self.kids = label, section, box, None


def dump_tree(rows, top):
    """Ordered Node list of one dump menu (``top`` = its label); leaves carry section and option box."""
    root = Node(top)
    root.kids = []
    for r in rows:
        parts = r["path"][len(top) + 1:].split("/")
        # a "/" inside a label: one the kit already has ("Soft/Hard Edges"), or a part starting with a space
        # ("Connect MASH to Type/ SVG") joins its left one
        merged, i = [], 0
        while i < len(parts):
            k = next((k for k in (4, 3, 2) if "/".join(parts[i:i + k]) in SLASH_LABELS and i + k <= len(parts)), 1)
            label = "/".join(parts[i:i + k])
            if merged and label.startswith(" "):
                merged[-1] += "/" + label
            else:
                merged.append(label)
            i += k
        node = root
        for i, part in enumerate(merged):
            for rx, sub in RUNTIME_LABELS:
                part = rx.sub(sub, part)
            last = i == len(merged) - 1
            if last:
                node.kids.append(Node(part, r["section"], bool(r["option_box"])))
            else:
                # a submenu continues while its label is the last entry at this level
                if not (node.kids and node.kids[-1].label == part and node.kids[-1].kids is not None):
                    sub = Node(part)
                    sub.kids = []
                    node.kids.append(sub)
                node = node.kids[-1]
    return root.kids


def menu_rows(dump, set_id, label, own):
    rows = [r for r in dump["menu_sets"][set_id] if r["path"].startswith(label + "/")
            and (r["menu_set"] == set_id) == own]
    half = len(rows) // 2
    if rows and len(rows) % 2 == 0 and rows[:half] == rows[half:]:      # a menu listed twice (Stereo)
        rows = rows[:half]
    return rows


def kit_entries(items):
    """[(item, divider before it or None)] for the kit's non-divider entries."""
    out, div = [], None
    for it in items:
        if it[0] == "-":
            div = it if div is None or it[1] else div
            continue
        out.append((it, div))
        div = None
    return out


def merge(items, nodes, prefix, boxes_old, boxes_new):
    """Merged item list of one menu level. ``items`` = kit items, ``nodes`` = dump Nodes; option boxes of the
    merged leaves (label paths, repeated labels numbered "#2" like ui/menu_tree.children) go to ``boxes_new``."""
    kit = [((RENAMES.get(f"{prefix}/{it[0]}", it[0]),) + tuple(it[1:]), div) for it, div in kit_entries(items)]
    for n in nodes:
        n.label = ALIASES.get(f"{prefix}/{n.label}", n.label)
    a = [it[0] for it, _d in kit]
    b = [n.label for n in nodes]
    pairs = []          # (kit item or None, dump node or None, kit divider before or None)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            pairs += [(it, n, div) for (it, div), n in zip(kit[i1:i2], nodes[j1:j2])]
            continue
        pairs += [(it, None, div) for it, div in kit[i1:i2]]       # kit only: kept
        pairs += [(None, n, None) for n in nodes[j1:j2]]           # Maya only: new
    # an item Maya moved: the kit's entry goes to Maya's place
    spare = {}
    for k, (it, n, div) in enumerate(pairs):
        if n is None:
            spare.setdefault(it[0], []).append(k)
    gone = set()
    for k, (it, n, div) in enumerate(pairs):
        if it is None and spare.get(n.label):
            j = spare[n.label].pop(0)
            pairs[k] = (pairs[j][0], n, pairs[j][2])
            gone.add(j)
    pairs = [q for k, q in enumerate(pairs) if k not in gone]
    # a submenu's section (the dump has leaves only): the kit's divider right before it, or none (it stays in the
    # section it is in); a new submenu: the previous leaf's
    where = {id(n): i for i, n in enumerate(nodes)}
    for it, n, div in pairs:
        if n is None or n.kids is None:
            continue
        if it is not None:
            n.section = div[1] if div is not None else None
            continue
        i = where[id(n)]
        prev = next((m.section for m in reversed(nodes[:i]) if m.kids is None), None)
        nxt = next((m.section for m in nodes[i + 1:] if m.kids is None), None)
        n.section = prev if prev is not None else nxt if nxt is not None else ""
    secs = [n.section if n is not None else None for _it, n, _d in pairs]
    # entries of unknown section (kit submenus, kit-only items) between two known sections: Maya's divider goes
    # right after the last known item, unless the kit already has that divider before the next known one
    k, last = 0, ""
    while k < len(pairs):
        if secs[k] is not None or pairs[k][2] is not None:
            last = secs[k] if secs[k] is not None else pairs[k][2][1]
            k += 1
            continue
        e = k
        while e < len(pairs) and secs[e] is None and pairs[e][2] is None:
            e += 1
        if e < len(pairs) and secs[e] is not None and secs[e] != last and \
                not (pairs[e][2] is not None and pairs[e][2][1] == secs[e]):
            secs[k:e] = [secs[e]] * (e - k)
        k = e
    out, cur, counts = [], "", {}
    for (it, n, div), sec in zip(pairs, secs):
        label = it[0] if it is not None else n.label
        path = _path(prefix, label, counts)
        item = build(it, n, path, boxes_old, boxes_new)
        want = None
        if sec is not None:
            if sec != cur:
                want = ("-", sec)
            elif div is not None and div[1] == "" and sec == "":
                want = div
            cur = sec
        elif div is not None:
            want = div
            cur = div[1]
        if want is not None:
            if out and out[-1][0] == "-":
                out[-1] = want if want[1] or not out[-1][1] else out[-1]
            elif out or want[1]:
                out.append(want)
        out.append(item)
    while out and out[-1][0] == "-":
        out.pop()
    return out


def _path(prefix, label, counts):
    n = counts[label] = counts.get(label, 0) + 1
    return f"{prefix}/{label}" + (f"#{n}" if n > 1 else "")


def build(it, n, path, boxes_old, boxes_new):
    """One merged entry: kit item ``it`` and/or dump node ``n`` at label path ``path``."""
    plain = path.split("#")[0] if "#" in path.rsplit("/", 1)[-1] else path
    kids = it[1] if it is not None and len(it) > 1 and it[1] else None
    if n is None or plain in KEEP or (kids is None and n.kids is not None and plain not in EXPAND and it is not None) \
            or (kids is not None and n.kids is None):
        # kit only, a run-time submenu, or a kit submenu Maya shows as one item: the kit's entry as it is
        if path in boxes_old:
            boxes_new.add(path)
        if kids:
            boxes_new.update(p for p in _walk_paths(kids, path) if p in boxes_old)
        return it
    if n.kids is None:
        if n.box:
            boxes_new.add(path)
        return (it[0] if it is not None else n.label,)
    if path in boxes_old:
        boxes_new.add(path)
    return (it[0] if it is not None else n.label, merge(kids or [], n.kids, path, boxes_old, boxes_new))


def _walk_paths(items, prefix):
    counts = {}
    for it in items:
        if it[0] == "-":
            continue
        p = _path(prefix, it[0], counts)
        yield p
        if len(it) > 1 and it[1]:
            yield from _walk_paths(it[1], p)


def _slash_labels(items):
    for it in items:
        if it[0] == "-":
            continue
        if "/" in it[0]:
            yield it[0]
        if len(it) > 1 and it[1]:
            yield from _slash_labels(it[1])


def generate(dump, menu_data_path=OUT):
    menu_sets, menus, boxes_old = load_menu_data(menu_data_path)
    for label, _set, _src, items in menus.values():
        SLASH_LABELS.update(_slash_labels(items))
    version = dump.get("maya", "2027")
    src = f"maya{version}"
    new_menus, boxes = {}, set()
    for name, (label, mset, _src, items) in menus.items():
        if mset in ("commonMenuSet", "(always visible)"):
            rows = menu_rows(dump, "modelingMenuSet", label, own=False)
        else:
            rows = menu_rows(dump, mset, label, own=True)
        if rows:
            merged = merge(items, dump_tree(rows, label), label, boxes_old, boxes)
        else:                                   # a plug-in menu the dump lacks: as it is
            merged = items
            boxes.update(p for p in _walk_paths(items, label) if p in boxes_old)
        new_menus[name] = (label, mset, src, merged)
    for name, (label, mset, dset) in NEW_MENUS.items():
        if name not in new_menus:
            rows = menu_rows(dump, dset, label, own=True)
            new_menus[name] = (label, mset, src, merge([], dump_tree(rows, label), label, set(), boxes))
    # common menus, then each set's, the always-visible ones last (as Maya's menu bar)
    always = [n for n in new_menus if new_menus[n][1] == "(always visible)"]
    new_menus = {n: new_menus[n] for n in [n for n in new_menus if n not in always] + always}
    return version, menu_sets, new_menus, boxes


def render(version, menu_sets, menus, boxes):
    lines = [
        "# SPDX-License-Identifier: GPL-3.0-or-later",
        f'"""Maya {version} main menu structure (generated by tools/gen_menu_data.py — do not edit).',
        "",
        "Menu labels and structure only, with the Maya menu sets. MENUS[name] = (label, menu set, source,",
        'items); item = (label,) | (label, [children]) | ("-", section label).',
        '"""',
        "",
        f"MENU_SETS = {menu_sets!r}",
        "",
        "MENUS = {",
    ]
    for name, value in menus.items():
        lines.append(f"    {name!r}: {value!r},")
    lines += ["}", "", "# Label paths of the items with a Maya option box.", "OPTION_BOXES = frozenset({"]
    lines += [f"    {p!r}," for p in sorted(boxes)]
    lines += ["})", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dump")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    dump = json.load(open(args.dump, encoding="utf-8"))
    version, menu_sets, menus, boxes = generate(dump)
    _sets, old_menus, old_boxes = load_menu_data(OUT)
    old = {p for lb, _s, _r, its in old_menus.values() for p in _walk_paths(its, lb)}
    new = {p for lb, _s, _r, its in menus.values() for p in _walk_paths(its, lb)}
    print(f"items {len(old)} -> {len(new)}; added {len(new - old)}, gone {len(old - new)}; "
          f"option boxes {len(old_boxes)} -> {len(boxes)}")
    for p in sorted(new - old):
        print("  +", p)
    for p in sorted(old - new):
        print("  -", p)
    for p in sorted(boxes ^ old_boxes):
        print("  box", "+" if p in boxes else "-", p)
    if not args.check:
        OUT.write_text(render(version, menu_sets, menus, boxes), encoding="utf-8")
        print("wrote", OUT)


if __name__ == "__main__":
    sys.exit(main())
