"""Separate rotate / scale pivots through FBX and Alembic: a rotated, scaled cube with its rotatePivot and scalePivot moved apart (and a child under it), exported by Maya and imported by the kit, and the kit's exports imported by Maya."""
PARITY = {'import': ['fbx', 'abc'], 'reexport': ['fbx', 'abc'], 'skip': ['uvs']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.xform(c, t=(2, 1, 0), ro=(0, 30, 15), s=(1, 2, 1))
cmds.xform(c, os=True, rp=(0.5, 0.5, 0), sp=(0, -0.5, 0.25))
k = cmds.polySphere(n="kid", r=0.3)[0]
cmds.parent(k, c)
cmds.xform(k, t=(0, 1, 0))
cmds.xform(k, os=True, rp=(0, 0, 0.5), sp=(0, 0, 0.5))
cmds.select(clear=True)
out_rp = cmds.xform(c, q=True, os=True, rp=True)
out_sp = cmds.xform(c, q=True, os=True, sp=True)
