"""Key > Create Subcharacter Set: character(-name sub) added to a parent character set."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Create Subcharacter Set', 'Control/Create Subcharacter Set']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
ch = cmds.character(a + ".translateX", a + ".translateY", name="hero")
sub = cmds.character(b + ".rotateY", name="arm")
cmds.character(sub, add=ch)
out_members = sorted(cmds.character(ch, q=True))
out_sub = sorted(cmds.character(sub, q=True))
