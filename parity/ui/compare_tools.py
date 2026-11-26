#!/usr/bin/env python3
"""Tools field by field: GUI Maya's Tool Settings (tool_settings_record.py -> maya_tools.jsonl: the Tool Settings
widgets with every frame open, and the context command's query flags) against the kit's Tool Settings after the same
menu item (blender_tool_record.py -> kit_tools.json: the kit dock / Tool-category panels drawn into a recording
layout, the operator a modal tool runs).

Per Maya tool (items and option boxes that start the same context are one row): Maya's fields (a label and the values
after it, maya_ui_record's reading), which of them the kit shows (normalised label against the kit's labels, property
names / texts, operator properties), defaults where both are numbers / booleans / choices, and the kit-only rows.
Writes out/tools_compare.json and the "Tools field by field" section (--report-section) that compare_ui.py appends
to report_ui.md.

    python3 compare_tools.py --maya <maya_tools.jsonl> --kit <kit_tools.json> [--json out] [--md section.md]
"""

import argparse
import json
from collections import OrderedDict
from pathlib import Path

import compare_ui as cu

HERE = Path(__file__).resolve().parent
# Tool Settings frames every Maya tool of a kind shares (not the tool's own settings): reported apart
SHARED_FRAMES = ("Common Selection Options", "Soft Selection", "Symmetry Settings", "Keyboard/Mouse Shortcuts",
                 "Color Settings", "Live Constraint Options")
# rows Maya draws as text, not settings
NOT_FIELDS = {"reset tool", "tool help"}


def kit_labels(rec):
    """{normalised label: (shown label, value)} of what the kit's Tool Settings show."""
    out = OrderedDict()
    prev = None
    for x in rec.get("settings") or []:
        t = x.get("t")
        if t == "prop" and x.get("text") == "" and prev is not None and prev.get("t") == "label":
            # a Maya label column (tool_settings._labelled): the label, then its control without text
            key = cu.norm(prev["text"])
            if key in out and out[key][1] is None:
                out[key] = (prev["text"], x.get("value"))
        prev = x
        if t == "label":
            out.setdefault(cu.norm(x["text"]), (x["text"], None))
        elif t == "prop":
            for lab in (x.get("text"), x.get("name")):
                if lab:
                    out.setdefault(cu.norm(lab), (lab, x.get("value")))
        elif t == "op" and x.get("text"):
            out.setdefault(cu.norm(x["text"]), (x["text"], None))
    for p in ((rec.get("operator") or {}).get("props") or []):
        out.setdefault(cu.norm(p["label"]), (p["label"], p.get("default")))
    return out


def same_default(mf, kv):
    mv = mf["values"]
    if not mv or kv is None:
        return None
    try:
        if mf["kind"] == "bool" and isinstance(kv, bool):
            return mv[0] == kv
        if mf["kind"] == "num" and isinstance(kv, (int, float)) and not isinstance(kv, bool):
            return abs(float(mv[0]) - float(kv)) <= 1e-3 * max(1.0, abs(float(mv[0])))
        if mf["kind"] in ("radio", "enum") and isinstance(kv, str):
            return cu.norm(mv[0]) == cu.norm(kv)
    except (TypeError, ValueError):
        return None
    return None


def compare(m, k):
    mfs = [f for f in cu.maya_fields(m.get("settings") or [])[0] if cu.norm(f["label"]) not in NOT_FIELDS]
    kl = kit_labels(k or {})
    rows, hit, ok = [], 0, 0
    for f in mfs:
        key = cu.norm(f["label"])
        alt = cu.norm(f.get("heading") or "")
        found = kl.get(key) or (kl.get(alt) if alt else None)
        r = {"label": f["label"], "maya": f["values"][:3], "kind": f["kind"]}
        if not key:
            r["status"] = "unlabelled"
        elif found is None:
            r["status"] = "missing in kit"
        else:
            hit += 1
            r["kit"] = found[1]
            d = same_default(f, found[1])
            r["status"] = "match" if d in (True, None) else "default differs"
            ok += 1 if d in (True, None) else 0
        rows.append(r)
    labelled = [r for r in rows if r["status"] != "unlabelled"]
    return {"maya_fields": len(labelled), "found": hit, "defaults_ok": ok, "fields": rows,
            "flags": {k2: v for k2, v in (m.get("flags") or {}).items() if not isinstance(v, dict)}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--maya", default=str(HERE / "out" / "tools" / "maya_tools.jsonl"))
    ap.add_argument("--kit", default=str(HERE / "out" / "kit_tools.json"))
    ap.add_argument("--json", default=str(HERE / "out" / "tools_compare.json"))
    ap.add_argument("--md", default=str(HERE / "out" / "tools_section.md"))
    a = ap.parse_args()
    maya = OrderedDict()
    for ln in open(a.maya):
        r = json.loads(ln)
        maya[(r["path"], r["kind"])] = r
    kit = {(r["path"], r["kind"]): r for r in json.load(open(a.kit))}
    tools = OrderedDict()
    for key, m in maya.items():
        if m.get("status") != "tool":
            continue
        title = (m.get("ctx") or {}).get("title") or (m.get("ctx") or {}).get("ctx")
        tid = (title, (m.get("ctx") or {}).get("class"), m.get("path").split("/")[-1] if title is None else "")
        t = tools.setdefault(tid, {"title": title, "class": (m.get("ctx") or {}).get("class"),
                                   "ctx_command": m.get("ctx_command"), "paths": [], "maya": m, "kit": None})
        t["paths"].append("%s%s" % (key[0], " [box]" if key[1] == "option" else ""))
        k = kit.get(key)
        if k and (t["kit"] is None or (not t["kit"].get("settings") and k.get("settings"))):
            t["kit"] = k
    rows = []
    for t in tools.values():
        k = t["kit"] or {}
        res = compare(t["maya"], k)
        res.update(title=t["title"], ctx_class=t["class"], ctx_command=t["ctx_command"], paths=t["paths"],
                   kit_tool=k.get("tool"), kit_label=(k.get("tool_label")[0] if isinstance(k.get("tool_label"), list) else k.get("tool_label")), kit_action=k.get("action"),
                   kit_status=k.get("status") or "not recorded")
        rows.append(res)
    json.dump(rows, open(a.json, "w"), indent=0, default=str)
    mf = sum(r["maya_fields"] for r in rows)
    hit = sum(r["found"] for r in rows)
    ok = sum(r["defaults_ok"] for r in rows)
    L = ["## Tools field by field", "",
         "GUI Maya's Tool Settings of every tool a menu item / option box starts (all frames open; "
         "`tool_settings_record.py`, plus the context command's query flags) against the kit's Tool Settings after "
         "the same item (`blender_tool_record.py`: the kit dock and Tool panels drawn into a recording layout, the "
         "operator a modal tool runs). Rows of the frames every tool shares (selection, soft selection, symmetry) "
         "are counted too.", "",
         "Tools: %d; Maya fields %d, found in the kit %d (%.0f%%), same default %d." % (
             len(rows), mf, hit, 100.0 * hit / max(mf, 1), ok), ""]
    for r in sorted(rows, key=lambda r: (r["title"] or "")):
        miss = [x["label"] for x in r["fields"] if x["status"] == "missing in kit"]
        diff = ["%s (Maya %s, kit %s)" % (x["label"], x["maya"], x.get("kit")) for x in r["fields"]
                if x["status"] == "default differs"]
        L.append("### %s (%s): %d/%d fields, kit %s" % (r["title"], r["ctx_class"], r["found"], r["maya_fields"],
                                                         r.get("kit_label") or r.get("kit_tool") or r["kit_status"]))
        L.append("- items: " + "; ".join(r["paths"][:6]) + (" ..." if len(r["paths"]) > 6 else ""))
        if miss:
            L.append("- missing in kit: " + ", ".join(miss[:40]) + (" ..." if len(miss) > 40 else ""))
        if diff:
            L.append("- default differs: " + "; ".join(diff[:20]))
        L.append("")
    Path(a.md).write_text("\n".join(L) + "\n")
    print("tools %d, maya fields %d, found %d, defaults ok %d" % (len(rows), mf, hit, ok))


if __name__ == "__main__":
    main()
