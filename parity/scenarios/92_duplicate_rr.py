"""duplicate -rr of a group with a child, then duplicate -rr of a moved cube three times (Duplicate with Transform style)."""
PARITY = {'limit': "two Blender objects can't share a name", "issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
grp = cmds.group(a, n="grp")
out_dup = cmds.duplicate(grp, rr=True)
out_dup_children = cmds.listRelatives(out_dup[0], children=True)
c = cmds.polyCube(n="step")[0]
cmds.move(1, 0, 0, c)
out_names = []
for _ in range(3):
    c = cmds.duplicate(c, rr=True)[0]
    cmds.move(1, 0, 0, c, r=True)
    out_names.append(c)
