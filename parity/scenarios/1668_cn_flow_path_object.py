"""Constrain > Motion Paths > Flow Path Object (FlowPathObject, defaults: lattice around the object) on a cube on a motion path."""
PARITY = {'limit': "Maya's ffd with Local off is a global Bernstein volume over the 5 x 2 x 2 lattice; Blender lattices interpolate Linear / Cardinal / Catmull-Rom / B-spline only, so the kit builds the flow with a Curve-modified lattice and the motion path muted (operators/flow_path_228.py): the points and the box / lattice channels differ", 'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Constrain/Motion Paths/Flow Path Object']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box", w=2)[0]
crv = cmds.curve(n="path", d=3, p=[(0, 0, 0), (5, 0, 5), (10, 0, 0), (15, 0, 5)])
mp = cmds.pathAnimation(c, crv, fractionMode=True, follow=True, startTimeU=1, endTimeU=24)
cmds.select(c)
mel.eval("FlowPathObject")
out_lat = sorted(cmds.ls(type="lattice"))
cmds.currentTime(12)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (c, i), world=True) for i in (0, 7)]
