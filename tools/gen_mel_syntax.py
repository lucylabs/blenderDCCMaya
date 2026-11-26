"""Build src/allset/mel/syntax.json (the MEL parser's flag table) from master/maya2027_cmd_syntax.json.

    python3 tools/gen_mel_syntax.py

The master file is Maya 2027's public ``help`` output per command (master/maya_dump_cmd_syntax.py, run in mayapy).
Kept per command: positional argument kinds of the synopsis and each flag as
"short long argcodes multi qarg": argcodes one letter per argument (S string, I int, F float / length / angle / time,
B on|off, R time / float range, X index range, A a list of strings or ints), multi 1 = multi-use, qarg 1 = takes its
arguments in query mode too ("Query Arg Mandatory"), 2 = optional.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "master", "maya2027_cmd_syntax.json")
DST = os.path.join(HERE, "..", "src", "allset", "mel", "syntax.json")
CODES = {"String": "S", "Name": "S", "Script": "S", "Int": "I", "UnsignedInt": "I", "Int64": "I", "Float": "F",
         "Length": "F", "Angle": "F", "Time": "F", "on|off": "B", "TimeRange": "R", "FloatRange": "R",
         "IndexRange": "X", "String[...]": "A", "Int[...]": "A"}


# MEL script commands Maya's ``help`` lists without flags: their flags from Autodesk's command reference
SCRIPT_FLAGS = {
    "shadingNode": ["al asLight - 0 0", "app asPostProcess - 0 0", "ar asRendering - 0 0", "as asShader - 0 0",
                    "at asTexture - 0 0", "au asUtility - 0 0", "icm isColorManaged - 0 0", "n name S 0 0",
                    "p parent S 0 0", "s shared - 0 0", "ss skipSelect - 0 0"],
    "hyperShade": ["a assign S 0 0", "o objects S 0 0", "dup duplicate - 0 0", "dt downstream - 0 0",
                   "ups upstream - 0 0", "rst resetGraph - 0 0", "rsg resetSwatchGraph - 0 0"],
}


def main():
    with open(SRC) as fh:
        data = json.load(fh)
    out = {}
    for name, rec in sorted(data.items()):
        if rec["type"] == "Run Time Command" or not rec["flags"]:
            continue          # no flag table (runtime commands, MEL script commands such as shadingNode)
        flags = []
        for short, long, types, multi in rec["flags"]:
            qarg = 0
            if "(Query" in types:
                qarg = 2 if "Optional)" in types else 1
            codes = "".join(CODES[t] for t in types if t in CODES)
            flags.append(" ".join([short, long, codes or "-", "1" if multi else "0", str(qarg)]))
        syn = rec["synopsis"].split()[1:]
        syn = [s for s in syn if s != "[flags]"]
        out[name] = [" ".join(syn), flags]
    for name, flags in SCRIPT_FLAGS.items():
        out[name] = [data.get(name, {}).get("synopsis", "").split(" ", 1)[-1], flags]
    with open(DST, "w") as fh:
        json.dump(out, fh, separators=(",", ":"), sort_keys=True)
    print(len(out), "commands ->", os.path.normpath(DST), os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()
