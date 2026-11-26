"""Edit > LOD (Level of Detail) > Ungroup LOD Group (LevelOfDetailUngroup) after Create LOD Group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/LOD (Level of Detail)/Ungroup LOD Group']}

import maya.cmds as cmds
import maya.mel as mel

cs = [cmds.polyCube(n="lod%d" % i)[0] for i in range(3)]
cmds.select(cs)
mel.eval("LevelOfDetailGroup")
cmds.select(cmds.ls(type="lodGroup"))
mel.eval("LevelOfDetailUngroup")
out_groups = cmds.ls(type="lodGroup")
out_parent = [cmds.listRelatives(c, parent=True) for c in cs]
