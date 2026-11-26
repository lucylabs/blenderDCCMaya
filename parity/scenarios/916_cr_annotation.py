"""Create > Annotation (annotate) on a cube with text 'hello'."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Annotation...']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_ann = cmds.annotate(c, tx="hello", p=(0, 2, 0))
out_text = cmds.getAttr(out_ann + ".text")
