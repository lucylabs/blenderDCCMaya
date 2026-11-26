"""Trax Editor > Create > Character Set (character) on a cube's translateX."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Create/Character Set']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
ch = cmds.character(c + ".translateX", c + ".translateY", n="char1")
out_ch = ch
out_members = sorted(cmds.character(ch, q=True))
