"""Maya ASCII: Create > Sets > Set: sets -n mySet of two cubes; query members and isMember (scene of 356_sets_create)"""
PARITY = {'dump': ['layers'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
c = cmds.polySphere()[0]
s = cmds.sets(a, b, name="mySet")
out_set = s
out_members = sorted(cmds.sets(s, q=True))
out_is = [cmds.sets(a, isMember=s), cmds.sets(c, isMember=s)]
