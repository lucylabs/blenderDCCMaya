"""nParticles > Make Collide (nClothMakeCollide) on a selected cube: an nRigid and a nucleus."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Make Collide']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c)
mel.eval("nClothMakeCollide")
out_r = cmds.ls(type="nRigid")
out_nu = cmds.ls(type="nucleus")
