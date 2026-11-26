"""Mesh > Smooth Proxy > Both Proxy and Subdiv Display (BothProxySubdivDisplay) after Toggle Proxy Display."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'limit': 'Smooth Proxy: kit uses a modifier, Maya a second mesh (design decision pending with the user)', 'menu': ['Mesh/Smooth Proxy/Both Proxy and Subdiv Display']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("SmoothProxy")
prox = [t for t in cmds.ls(transforms=True) if t.startswith("box") and t not in ("box", "boxSmoothProxyGroup")][0]
cmds.select(prox)
mel.eval("ToggleProxyDisplay")
cmds.select(prox)
mel.eval("BothProxySubdivDisplay")
out_vis = {s: cmds.getAttr(s + ".visibility") for s in sorted(cmds.ls(type="mesh"))}
