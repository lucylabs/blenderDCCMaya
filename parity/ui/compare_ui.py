#!/usr/bin/env python3
"""Compare GUI Maya's windows / option boxes / tools (out/maya_ui.jsonl, run_maya_ui.py) with the kit's
(out/kit_ui.json, run_blender_ui.sh) and write parity/report_ui.md + out/ui_compare.json (the gallery reads it).

Per option box: window title, command button, fields (label, kind, default, choices) in order. Maya's window is read
as its visible Qt widgets in layout order (a label starts a field; line edits, radio buttons, combo boxes and
unlabelled check boxes after it are its value; a labelled check box is a field of its own).
"""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent.parent
BUTTONS_END = {"close", "apply", "apply and close", "reset tool", "tool help", "cancel"}


def norm(s):
    s = (s or "").replace("…", "").replace("...", "")
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"[^a-z0-9%]+", " ", s.lower()).strip()


def maya_fields(qt):
    """Visible widgets -> (fields, buttons, menus, tabs)."""
    fields, buttons, menus, tabs = [], [], [], []
    cur = None
    for cls, text, st in qt:
        dis = st.endswith("-")
        st = st.rstrip("-")
        if cls == "QMenuBar":
            menus = text.split("|")
        elif cls == "QTabBar":
            tabs.append(text.split("|"))
        elif cls == "QLabel":
            if not text:
                continue
            cur = {"label": text, "values": [], "radio": [], "kind": "label", "en": not dis}
            fields.append(cur)
        elif cls in ("QLineEdit", "QDoubleSpinBox", "QSpinBox", "QAbstractSpinBox"):
            if cur is None or cur["kind"] not in ("label", "num"):
                cur = {"label": "", "values": [], "radio": [], "kind": "num", "en": not dis}
                fields.append(cur)
            cur["kind"] = "num"
            cur["values"].append(st[1:] if st.startswith("=") else st)
        elif cls == "QComboBox":
            if cur is None or cur["kind"] != "label":
                cur = {"label": "", "values": [], "radio": [], "kind": "label", "en": not dis}
                fields.append(cur)
            cur.update(kind="enum", items=text.split("|"), values=[st[1:]])
        elif cls == "QRadioButton":
            if cur is None or cur["kind"] not in ("label", "radio"):
                cur = {"label": "", "values": [], "radio": [], "kind": "label", "en": not dis}
                fields.append(cur)
            cur["kind"] = "radio"
            cur["radio"].append(text)
            if st == "on":
                cur["values"] = [text]
        elif cls == "QCheckBox":
            if not text and cur is not None and cur["kind"] == "label":
                cur.update(kind="bool", values=[st == "on"])
                continue
            f = {"label": text, "values": [st == "on"], "radio": [], "kind": "bool", "en": not dis,
                 "heading": cur["label"] if cur is not None and cur["kind"] == "label" else None}
            fields.append(f)
            cur = f if not text else None
            if text:
                cur = None
        elif cls in ("QPushButton", "QToolButton"):
            if text:
                buttons.append(text)
    # a label that got no value: a heading of the check boxes after it, or a section caption
    out = []
    for f in fields:
        if f["kind"] == "label":
            continue
        if (out and f["kind"] == "radio" and out[-1]["kind"] == "radio" and f["label"] == out[-1]["label"]
                and f["label"]):
            # one radio group laid out on two rows (NURBS Cylinder "Axis: X Y Z / Free Active view"): one field
            out[-1]["radio"] += f["radio"]
            out[-1]["values"] = out[-1]["values"] or f["values"]
            continue
        out.append(f)
    return out, buttons, menus, tabs


def kit_fields(win):
    out = []
    for f in win.get("fields", []):
        label = f["label"] or ""
        alt = f.get("text") or ""
        out.append({"label": label, "alt": alt, "kind": f["kind"], "default": f["default"], "items": f.get("items")})
    return out


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def same_value(mf, kf):
    """None when comparable and equal, else a short text of the difference ("" = not comparable)."""
    k, d = kf["kind"], kf["default"]
    mv = mf["values"]
    if not mv:
        return ""
    if mf["kind"] == "bool":
        if k == "bool":
            return None if bool(d) == mv[0] else "%s vs %s" % (mv[0], d)
        return ""
    if mf["kind"] == "num":
        ds = d if isinstance(d, list) else [d]
        ms = [num(v) for v in mv]
        if k in ("enum", "bool", "curve", "ramp", "string"):
            return ""
        if len(ds) != len(ms):
            if len(ms) >= 1 and len(ds) == 1 and ms[0] is not None and num(ds[0]) is not None \
                    and abs(ms[0] - float(ds[0])) < 1e-3:
                return None
            return "%s vs %s" % (mv, d)
        for a, b in zip(ms, ds):
            if a is None or num(b) is None:
                return ""
            if abs(a - float(b)) > 1e-3 * max(1.0, abs(a)):
                return "%s vs %s" % (mv if len(mv) > 1 else mv[0], d)
        return None
    if mf["kind"] in ("radio", "enum"):
        if k == "enum":
            return None if norm(mv[0]) == norm(str(d)) else "%r vs %r" % (mv[0], d)
        if k == "bool" and len(mf["radio"]) == 2:
            want = norm(mv[0]) == norm(mf["radio"][0])
            return None if bool(d) == want else "%r vs %s" % (mv[0], d)
        return ""
    return ""


def compare_option(m, k):
    """One option box: {"verdict", "diffs": [...], counts}."""
    win = m["windows"][0]
    title = win.get("title") or ""
    mfs, buttons, menus, tabs = maya_fields(win.get("qt") or [])
    cmd_btn = [b for b in buttons if norm(b) not in BUTTONS_END]
    res = {"maya_title": title, "maya_fields": len(mfs), "maya_buttons": buttons, "maya_menus": menus,
           "maya_window": win.get("name"), "shot": win.get("shot"), "diffs": [], "fields": []}
    if not k or not k.get("mapped"):
        res["verdict"] = "kit: unmapped"
        return res
    kw = k.get("window")
    if not kw:
        res["verdict"] = "kit: " + {"redo": "settings in Adjust Last Operation", "dialog": "operator dialog",
                                    "tool": "tool settings", "menu": "menu", "none": "no option box"}.get(k.get("box"), k.get("box") or "?")
        op = k.get("operator") or {}
        labels = {norm(p["label"]) for p in op.get("props", [])}
        res["kit_props"] = len(op.get("props", []))
        res["label_hits"] = sum(1 for f in mfs if norm(f["label"]) in labels)
        return res
    if kw.get("generic"):
        res["verdict"] = "kit: generic window"
        res["kit_title"] = kw["title"]
        return res
    kfs = kit_fields(kw)
    res["kit_title"] = kw["title"]
    if norm(kw["title"]) != norm(title):
        res["diffs"].append("title: Maya %r, kit %r" % (title, kw["title"]))
    if cmd_btn and kw.get("command") and norm(cmd_btn[-1]) != norm(kw["command"]):
        res["diffs"].append("command button: Maya %r, kit %r" % (cmd_btn[-1], kw["command"]))
    missing_doc = [norm(x) for x in kw.get("missing", [])]
    used = set()
    order = []
    for mf in mfs:
        keys = {norm(mf["label"])}
        if mf.get("heading"):
            keys.add(norm(mf["heading"]))
        hit = None
        for i, kf in enumerate(kfs):
            if i in used:
                continue
            if norm(kf["label"]) in keys or (kf["alt"] and norm(kf["alt"]) in keys):
                hit = i
                break
        row = {"label": mf["label"], "maya": mf["values"][:4], "kind": mf["kind"]}
        if hit is None:
            doc = any(norm(mf["label"]) and (norm(mf["label"]) in d or d in norm(mf["label"])) for d in missing_doc if d)
            if not norm(mf["label"]):
                row["status"] = "unlabelled"
            else:
                row["status"] = "documented missing" if doc else "missing in kit"
                if not doc:
                    res["diffs"].append("field missing in kit: %r" % mf["label"])
        else:
            used.add(hit)
            order.append(hit)
            kf = kfs[hit]
            row["kit"] = kf["default"]
            v = same_value(mf, kf)
            if v:
                row["status"] = "default differs"
                res["diffs"].append("default of %r: Maya %s (Maya vs kit)" % (mf["label"], v))
            else:
                row["status"] = "match" if v is None else "label match"
            if mf["kind"] in ("enum", "radio") and kf["kind"] == "enum" and kf.get("items"):
                mi = [norm(x) for x in (mf.get("items") or mf["radio"])]
                ki = [norm(x) for x in kf["items"]]
                if mf.get("items") and len("|".join(mf["items"])) >= 155:
                    # maya_ui_record keeps 160 characters of a combo's items: compare the whole items it kept
                    mi = mi[:-1]
                    ki = ki[:len(mi)]
                if mi and mi != ki:
                    res["diffs"].append("choices of %r: Maya %s, kit %s" % (mf["label"], mf.get("items") or mf["radio"], kf["items"]))
                    row["status"] = "choices differ"
        res["fields"].append(row)
    for i, kf in enumerate(kfs):
        if i not in used:
            res["diffs"].append("kit-only field: %r" % (kf["label"] or kf["alt"]))
    if order != sorted(order):
        res["diffs"].append("field order differs")
    res["kit_fields"] = len(kfs)
    res["matched"] = len(used)
    res["defaults_ok"] = sum(1 for r in res["fields"] if r["status"] == "match")
    res["verdict"] = "match" if not res["diffs"] else "differs"
    return res


def compare_item(m, k):
    res = {"diffs": []}
    wins = m.get("windows") or []
    res["maya_titles"] = [w.get("title") for w in wins]
    res["shot"] = next((w.get("shot") for w in wins if w.get("shot")), None)
    if m.get("tool"):
        res["maya_tool"] = m["tool"].get("title")
    if not k or not k.get("mapped"):
        res["verdict"] = "kit: unmapped"
        return res
    a = k.get("action") or []
    res["kit_action"] = "%s %s" % (a[0], a[1]) if a else ""
    op = k.get("operator") or {}
    res["kit_title"] = op.get("title") or (k.get("tool") or {}).get("id")
    if op.get("missing"):
        res["verdict"] = "kit: operator missing"
        return res
    if m.get("tool"):
        st = m["tool"].get("settings")      # maya_ui_record: a dump dict; editor_menu_record: the Qt list itself
        settings = (st if isinstance(st, list) else (st or {}).get("qt")) or next(
            (w.get("qt") for w in wins if w.get("name") == "ToolSettings"), [])
        res["maya_tool_fields"] = len(maya_fields(settings or [])[0])
        kt = k.get("tool")
        mfs = maya_fields(settings or [])[0]
        if not kt:
            # the kit starts the tool through an operator (a modal tool, a paint mode, a tool switch)
            kt = {"label": op.get("title") or (k.get("window") or {}).get("title") or ""}
            labels = {norm(p["label"]) for p in op.get("props", [])}
            res["settings_hits"] = sum(1 for f in mfs if norm(f["label"]) in labels)
            kind = "tool (kit operator)"
        else:
            kind = "tool"
        if True:
            res["kit_tool"] = kt.get("label")
            mt, kl = norm(m["tool"].get("title")), norm(kt.get("label"))
            same = mt == kl or mt == kl + " tool" or kl == mt + " tool"
            res["verdict"] = kind + (": same name" if same else ": name differs")
            if not same:
                res["diffs"].append("tool name: Maya %r, kit %r" % (m["tool"].get("title"), kt.get("label")))
        return res
    res["verdict"] = "kit: mapped"
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--maya", default=str(HERE / "out" / "maya_ui.jsonl"))
    ap.add_argument("--kit", default=str(HERE / "out" / "kit_ui.json"))
    ap.add_argument("--report", default=str(PROJ / "parity" / "report_ui.md"))
    ap.add_argument("--json", default=str(HERE / "out" / "ui_compare.json"),
                    help="per-row comparison (a worker's own copy: pass its own path)")
    ap.add_argument("--no-summary", action="store_true", help="don't rewrite the committed ui_summary.json")
    ap.add_argument("--targets", default=str(HERE / "targets.json"))
    ap.add_argument("--section", default="",
                    help="write a section of report_ui.md with this heading instead of the whole report (editor "
                         "menus: out/editors_section.md, which the main report appends)")
    a = ap.parse_args()
    maya = {}
    for ln in open(a.maya):
        r = json.loads(ln)
        maya[(r["path"], r["kind"])] = r
    kit = {(r["path"], r["kind"]): r for r in json.load(open(a.kit))}
    targets = json.load(open(a.targets))
    rows = []
    for t in targets:
        key = (t["path"], t["kind"])
        m, k = maya.get(key), kit.get(key)
        row = {"path": t["path"], "kind": t["kind"]}
        if m is None:
            row.update(verdict="not recorded", diffs=[])
        elif m.get("status") in ("modal / hang", "maya exited", "not in menus", "recorder error", "no command"):
            row.update(verdict="maya: " + m["status"], diffs=[], note=m.get("note") or m.get("error") or "")
        elif t["kind"] == "option" and m.get("windows") and any(w.get("type") == "window" and w["name"] != "ToolSettings"
                                                               for w in m["windows"]):
            m2 = dict(m, windows=[w for w in m["windows"] if w.get("type") == "window" and w["name"] != "ToolSettings"])
            row.update(compare_option(m2, k))
        elif t["kind"] == "option" and m.get("tool"):
            row.update(compare_item(m, k))
            row["maya_kind"] = "tool"
        else:
            row.update(compare_item(m, k))
            row["maya_kind"] = m.get("status")
        if k:
            row["kit_box"] = k.get("box")
        rows.append(row)
    json.dump(rows, open(a.json, "w"), indent=0)
    # compact, committed summary (master/build_master.py reads it; out/ is git-ignored)
    summ = [{"path": r["path"], "kind": r["kind"], "verdict": r["verdict"], "diffs": len(r.get("diffs", [])),
             "fields": r.get("maya_fields"), "matched": r.get("matched")} for r in rows]
    if not a.no_summary:
        (HERE / "ui_summary.json").write_text(json.dumps(summ, indent=0))
    write_report(rows, a.report, a.section)


def write_report(rows, path, section=""):
    opt = [r for r in rows if r["kind"] == "option"]
    item = [r for r in rows if r["kind"] == "item"]
    vo = Counter(r["verdict"] for r in opt)
    vi = Counter(r["verdict"] for r in item)
    cmpd = [r for r in opt if r["verdict"] in ("match", "differs")]
    mf = sum(r.get("maya_fields", 0) for r in cmpd)
    hit = sum(r.get("matched", 0) for r in cmpd)
    ok = sum(r.get("defaults_ok", 0) for r in cmpd)
    dcount = Counter()
    for r in cmpd:
        for d in r["diffs"]:
            dcount[d.split(":")[0].split(" of ")[0]] += 1
    L = ["# UI parity: windows, option boxes and tools (GUI Maya 2027.3 vs the kit)", "",
         "Second comparison layer for the menu items the scripted harness can't check (they open a window, an option "
         "box or a tool). GUI Maya on :0 (scratch MAYA_APP_DIR: factory option values) opens each item through its "
         "menu command (`menuItem -q -command`, option boxes included) and records every new window / workspace "
         "control structurally (visible Qt widgets in layout order; maya.cmds control tree; menu bar) with a "
         "screenshot; the current tool context and its Tool Settings for tools. The kit side (headless Blender, Maya "
         "mode) records what the same item's option box / action opens: its option window spec (title, command "
         "button, fields, defaults, choices, greyed 'Not in Blender' lines), the operator whose settings it shows, or "
         "the tool. Runner: `parity/ui/` (README in run order below).", "",
         "## Summary", "",
         "Targets: %d (%d option boxes, %d window / editor / tool items)." % (len(rows), len(opt), len(item)), "",
         "| Option boxes | count |", "|---|---|"]
    L += ["| %s | %d |" % (k, v) for k, v in vo.most_common()]
    L += ["", "Option windows compared field by field: %d; Maya fields %d, found in the kit's window %d (%.0f%%), "
          "same default %d." % (len(cmpd), mf, hit, 100.0 * hit / max(mf, 1), ok), "",
          "| Difference kind (option windows) | occurrences |", "|---|---|"]
    L += ["| %s | %d |" % (k, v) for k, v in dcount.most_common()]
    L += ["", "| Window / editor / tool items | count |", "|---|---|"]
    L += ["| %s | %d |" % (k, v) for k, v in vi.most_common()]
    L += ["", "## Option windows that differ", ""]
    for r in sorted(cmpd, key=lambda r: r["path"]):
        if r["verdict"] != "differs":
            continue
        L.append("### %s: %s (%d/%d fields)" % (r["path"], r["maya_title"], r.get("matched", 0), r.get("maya_fields", 0)))
        L += ["- " + d for d in r["diffs"][:25]]
        L.append("")
    L += ["## Option windows that match", ""]
    L += ["- %s: %s (%d fields)" % (r["path"], r["maya_title"], r.get("maya_fields", 0))
          for r in sorted(cmpd, key=lambda r: r["path"]) if r["verdict"] == "match"]
    L += ["", "## Option boxes without a kit option window", ""]
    for r in sorted(opt, key=lambda r: (r["verdict"], r["path"])):
        if r["verdict"] in ("match", "differs"):
            continue
        extra = ""
        if "label_hits" in r:
            extra = " (Maya %d fields, %d found among the operator's %d settings)" % (
                r.get("maya_fields", 0), r["label_hits"], r.get("kit_props", 0))
        elif r.get("maya_tool"):
            extra = " (Maya tool: %s)" % r["maya_tool"]
        elif r.get("note"):
            extra = " (%s)" % r["note"][:120]
        L.append("- %s [%s]: %s%s" % (r["path"], r.get("maya_title") or ", ".join(x for x in r.get("maya_titles", []) if x),
                                      r["verdict"], extra))
    L += ["", "## Window / editor / tool items", ""]
    for r in sorted(item, key=lambda r: (r["verdict"], r["path"])):
        titles = ", ".join(x for x in r.get("maya_titles", []) if x)
        tool = (" tool %s" % r["maya_tool"]) if r.get("maya_tool") else ""
        kit = (" -> kit %s" % r.get("kit_action")) if r.get("kit_action") else ""
        L.append("- %s: Maya %s%s; %s%s" % (r["path"], titles or r.get("maya_kind") or "", tool, r["verdict"], kit))
    if section:
        # one section of report_ui.md: headings one level down, the general introduction left out
        body = L[L.index("## Summary") + 2:]
        L = ["## " + section, ""] + [("#" + x) if x.startswith("#") else x for x in body]
        Path(path).write_text("\n".join(L) + "\n")
        print("option boxes:", dict(vo))
        print("items:", dict(vi))
        return
    # the tools (compare_tools.py) and editor menus (compare_ui.py --section) sections, when those have been run
    for extra in ("tools_section.md", "editors_section.md", "arnold_section.md"):
        f = HERE / "out" / extra
        if f.exists():
            L += [""] + f.read_text().rstrip("\n").split("\n")
    Path(path).write_text("\n".join(L) + "\n")
    print("option boxes:", dict(vo))
    print("items:", dict(vi))
    print("fields: maya %d, matched %d, defaults ok %d" % (mf, hit, ok))


if __name__ == "__main__":
    main()
