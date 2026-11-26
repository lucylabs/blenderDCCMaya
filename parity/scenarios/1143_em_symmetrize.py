"""Edit Mesh > Symmetrize (Symmetrize, object X symmetry): a cube with its +X vertices moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Symmetrize']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box", sx=2)[0]
cmds.move(1, 0.5, 0, c + ".vtx[2]", r=True)
cmds.symmetricModelling(symmetry=True, about="object", axis="x")
cmds.select(c + ".vtx[0]")
mel.eval("Symmetrize")
cmds.symmetricModelling(symmetry=False)   # Maya keeps symmetry on in its prefs: restore it
