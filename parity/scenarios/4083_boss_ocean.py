"""Bifrost > Boss > Create Boss Ocean (BOSS spectral wave on a plane)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Boss/Create Ocean'], 'dump': ['xgen'], 'unverified': 'Bifrost is not installed in this Maya 2027.3 (no bifrostGraph / Boss plug-in); record once it is installed', 'todo': "BOSS ocean: map to Blender's Ocean modifier"}

import maya.cmds as cmds

cmds.loadPlugin("Boss")
plane = cmds.polyPlane(w=100, h=100, sx=50, sy=50)[0]
wave = cmds.createNode("BossSpectralWave")
out_wave = wave
