"""Dump the flag syntax of every Maya command (public ``help`` command) for the kit's MEL parser.

    flock -o /tmp/claude-1000/mayapy.lock /usr/autodesk/maya2027/bin/mayapy master/maya_dump_cmd_syntax.py

Writes master/maya2027_cmd_syntax.json: {command: {"type": "Command" | "Script" | ..., "synopsis": str,
"flags": [[short, long, [arg types], multi_use], ...]}}. Arg types are Maya's help words (String, Int, Float,
Length, Angle, Time, on|off, UnsignedInt, Script, ...). Only the public ``help`` output is read.
"""

import json
import os
import re

import maya.standalone

maya.standalone.initialize(name="python")
import maya.cmds as cmds  # noqa: E402

for plug in ["Unfold3D", "modelingToolkit", "polyBoolean", "matrixNodes", "quatNodes", "fbxmaya", "objExport",
             "AbcExport", "AbcImport"]:
    try:
        cmds.loadPlugin(plug, quiet=True)
    except Exception as ex:
        print("plug-in", plug, ex)

FLAG = re.compile(r"^\s*-(\w+)\s+-(\w*)\s*(.*?)\s*$")     # long name "-": same as the short one
out = {}
for name in sorted(set(cmds.help("*", list=True) or [])):
    try:
        text = cmds.help(name)
    except Exception:
        continue
    if not text:
        continue
    rec = {"type": "", "synopsis": "", "flags": []}
    for line in text.splitlines():
        if line.startswith("Synopsis:"):
            rec["synopsis"] = line[len("Synopsis:"):].strip()
        elif line.startswith("Command Type:"):
            rec["type"] = line[len("Command Type:"):].strip()
        else:
            m = FLAG.match(line)
            if m:
                rest = m.group(3)
                multi = "(multi-use)" in rest
                rest = rest.replace("(multi-use)", "").strip()
                rec["flags"].append([m.group(1), m.group(2) or m.group(1), rest.split() if rest else [], multi])
    out[name] = rec
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "maya2027_cmd_syntax.json")
with open(path, "w") as fh:
    json.dump(out, fh, indent=0, sort_keys=True)
print(len(out), "commands ->", path)
maya.standalone.uninitialize()
