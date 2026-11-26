"""Maya ASCII: Set membership: sets -addElement then -remove; an empty set (-em) filled with -add (scene of 357_sets_add_remove)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polyCube()[0]
s = cmds.sets(a, name="editSet")
cmds.sets(b, c, addElement=s)
cmds.sets(a, remove=s)
e = cmds.sets(empty=True, name="emptySet")
cmds.sets(a, add=e)
out_s = sorted(cmds.sets(s, q=True))
out_e = sorted(cmds.sets(e, q=True))
