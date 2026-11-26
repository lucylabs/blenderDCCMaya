"""Partition: two sets in partition1 (exclusive membership); partition -q lists them."""
PARITY = {'dump': ['layers']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
s1 = cmds.sets(a, name="partA")
s2 = cmds.sets(b, name="partB")
p = cmds.partition(s1, s2, name="partition1")
out_sets = sorted(cmds.partition(p, q=True))
