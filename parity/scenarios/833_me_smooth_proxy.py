"""Mesh > Smooth Proxy > Subdiv Proxy (default options) on a cube: proxy group and smoothed mesh."""
PARITY = {'limit': "design decision pending with the user: the kit's Subdiv Proxy is one object (the cage mesh + a Subsurf modifier, operators/global_keys4.py proxy_action), Maya makes a second smoothed mesh box1 (polySmoothProxy) and groups both under boxSmoothProxyGroup; matching needs a two-object proxy redesign, not done here", 'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth Proxy/Subdiv Proxy']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.select(c)
mel.eval("SmoothProxy")
out_sel = cmds.ls(sl=True)
