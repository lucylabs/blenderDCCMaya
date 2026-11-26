"""Control > Merge Character Sets (MergeCharacterSet) of three character sets on one cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Control/Merge Character Sets']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
a = cmds.character(c + ".translateX", n="charA")
b = cmds.character(c + ".translateY", n="charB")
d = cmds.character(c + ".rotateY", n="charC")
cmds.select(a, b, d)
mel.eval("MergeCharacterSet")
out_chars = sorted(cmds.ls(type="character"))
out_members = sorted(cmds.character(out_chars[0], q=True) or [])
