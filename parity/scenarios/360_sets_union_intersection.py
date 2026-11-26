"""Set queries: sets -union / -intersection / -subtract of two overlapping sets."""
PARITY = {'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
s1 = cmds.sets(a, b, name="setOne")
s2 = cmds.sets(b, c, name="setTwo")
out_union = sorted(cmds.sets(s1, union=s2))
out_inter = sorted(cmds.sets(s1, intersection=s2))
out_sub = sorted(cmds.sets(s1, subtract=s2))
