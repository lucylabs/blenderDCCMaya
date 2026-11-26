"""Edit Mesh > Flip (FlipMesh, object X symmetry) on an asymmetric cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Flip']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box", sx=2)[0]
cmds.move(1, 0.5, 0, c + ".vtx[2]", r=True)
cmds.symmetricModelling(symmetry=True, about="object", axis="x")
cmds.select(c)
mel.eval("FlipMesh")
cmds.symmetricModelling(symmetry=False)   # Maya keeps symmetry on in its prefs: restore it
