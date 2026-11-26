"""Texel density: texGetTexelDensity 1024 (MEL) on a 2x1x1 cube, then texSetTexelDensity 256 1024."""
PARITY = {'tol': {'out': 0.01}}

import maya.cmds as cmds

import maya.mel as mel
cube = cmds.polyCube(w=2)[0]
cmds.select(cube)
out_density = mel.eval("texGetTexelDensity 1024")
mel.eval("texSetTexelDensity 256 1024")
out_density_after = mel.eval("texGetTexelDensity 1024")
