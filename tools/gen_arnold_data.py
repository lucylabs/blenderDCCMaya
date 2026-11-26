"""Build the kit's Arnold (MtoA) node table from the Maya dump.

    python3 kit/tools/gen_arnold_data.py

Reads master/mtoa2027_nodes.json (written in mayapy by master/maya_dump_arnold.py from public maya.cmds queries:
listAttr / attributeQuery / getAttr / nodeType / getClassification) and writes
kit/src/allset/command_line/arnold_nodes.json, the compact table command_line/arnold_data.py reads:

{"mtoa": "5.6.4", "nodes": {type: {"inh": [...], "cls": [...], "all": [listAttr], "key": [listAttr -k],
  "dag": 0 | 1, "a": {attr: rec}, "al": {attribute: alias listAttr shows}}}, "ext": {maya type: {"all": [ai attrs in order], "key": [...], "a": {...}}},
  "globals": {node: {"type": t, "set": {attr: value}, "in": [[dst attr, src plug], ...]}}}

rec (only the fields that differ from a plain float input): "sn" short name, "at" attributeQuery type, "t" getAttr
-type, "v" getAttr value (absent: "e" the error text), "min" / "max" / "smin" / "smax", "en" enum names,
"ch" children, "p" parent, "m" multi, "k" keyable, "r" / "w" / "c" readable / writable / connectable (0 when not),
"h" hidden, "col" used as colour, "mi" multi indices."""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "master", "mtoa2027_nodes.json")
DST = os.path.join(ROOT, "kit", "src", "allset", "command_line", "arnold_nodes.json")


def _one(v):
    return v[0] if isinstance(v, list) and len(v) == 1 else v


def compact(rec):
    out = {"sn": rec.get("sn"), "at": rec.get("at")}
    if rec.get("type") is not None:
        out["t"] = rec["type"]
    if "value" in rec:
        out["v"] = rec["value"]
    elif "value_error" in rec:
        out["e"] = rec["value_error"]
    for k in ("min", "max", "smin", "smax"):
        if k in rec:
            out[k] = _one(rec[k])
    if rec.get("enum"):
        out["en"] = rec["enum"][0]
    if rec.get("children"):
        out["ch"] = rec["children"]
    if rec.get("parent"):
        out["p"] = rec["parent"]
    for k, short in (("multi", "m"), ("k", "k"), ("h", "h"), ("color", "col")):
        if rec.get(k):
            out[short] = 1
    for k in ("r", "w", "c"):
        if rec.get(k) is False:
            out[k] = 0
    if rec.get("mi"):
        out["mi"] = rec["mi"]
    if "default" in rec:
        out["d"] = _one(rec["default"])
    return out


def main():
    with open(SRC, encoding="utf-8") as fh:
        data = json.load(fh)
    out = {"mtoa": data["mtoa"], "maya": data["maya"], "nodes": {}, "ext": {}, "globals": {}}
    for t, rec in sorted(data["nodes"].items()):
        if "error" in rec:
            continue
        out["nodes"][t] = {"inh": rec["inherited"], "cls": rec["classification"], "all": rec["all"],
                           "key": rec["keyable"], "dag": int("dagNode" in rec["inherited"]),
                           "a": {a: compact(r) for a, r in rec["attrs"].items()}}
        al = rec.get("aliases") or []
        if al:      # {attribute: alias}: listAttr shows the alias, attributeQuery -longName the attribute
            out["nodes"][t]["al"] = {real: alias for alias, real in zip(al[::2], al[1::2])}
    for t, rec in sorted(data["extensions"].items()):
        if not rec["all_ai"]:
            continue
        out["ext"][t] = {"all": rec["all_ai"], "key": rec["keyable_ai"],
                         "a": {a: compact(r) for a, r in rec["attrs"].items()}}
        al = rec.get("aliases") or []
        if al:
            out["ext"][t]["al"] = {real: alias for alias, real in zip(al[::2], al[1::2])}
    for node, rec in sorted(data["globals"].items()):
        base = data["nodes"][rec["type"]]["attrs"]
        changed = {a: r["value"] for a, r in rec["attrs"].items()
                   if "value" in r and base.get(a, {}).get("value") != r["value"]}
        conns = rec.get("connections") or []
        ins = []                 # [destination attribute, source plug] in Maya's listConnections order
        for own, other in zip(conns[::2], conns[1::2]):
            attr = own.split(".", 1)[1]
            if attr != "message":
                ins.append([attr, other])
        out["globals"][node] = {"type": rec["type"], "set": changed, "in": ins}
    out["globals_order"] = data.get("globals_created", [])
    with open(DST, "w", encoding="utf-8") as fh:
        json.dump(out, fh, separators=(",", ":"), sort_keys=True)
    print(len(out["nodes"]), "types,", len(out["ext"]), "extended Maya types ->", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()
