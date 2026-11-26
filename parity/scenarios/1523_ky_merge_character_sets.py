"""Key > Merge Character Sets (MergeCharacterSet): two character sets selected."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Key/Merge Character Sets']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
a = cmds.character(c + ".translateX", n="charA")
b = cmds.character(c + ".translateY", n="charB")
cmds.select(a, b)
mel.eval("MergeCharacterSet")
out_chars = sorted(cmds.ls(type="character"))
out_members = sorted(cmds.character(out_chars[0], q=True) or [])
