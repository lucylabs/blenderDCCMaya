"""Fields/Solvers > Uniform (Uniform runtime command, defaults) with nothing selected: a uniformField at the origin."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Uniform']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
mel.eval("Uniform")
out_f = cmds.ls(type="uniformField")
out_mag = round(cmds.getAttr(out_f[0] + ".magnitude"), 4)
out_att = round(cmds.getAttr(out_f[0] + ".attenuation"), 4)
