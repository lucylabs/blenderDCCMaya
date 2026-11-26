"""nCloth > Convert Texture to Vertex Map > Stickiness (nClothTextureMapToVtxMap stickinessMap ""): a black-grey-white V ramp on the nCloth.stickinessMap sampled at each vertex's UV into stickinessPerVertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Convert Texture to Vertex Map/Stickiness']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=3, sy=3)[0]
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
r = cmds.shadingNode("ramp", asTexture=True, n="rmp")
for i, (p, c) in enumerate(((0.0, 0.0), (0.5, 0.2), (1.0, 1.0))):
    cmds.setAttr(r + ".colorEntryList[%d].position" % i, p)
    cmds.setAttr(r + ".colorEntryList[%d].color" % i, c, c, c, type="double3")
cmds.setAttr(r + ".alphaIsLuminance", 1)
cmds.connectAttr(r + ".outAlpha", cs + ".stickinessMap")
cmds.setAttr(cs + ".stickinessMapType", 2)
cmds.select(pl)
mel.eval('nClothTextureMapToVtxMap stickinessMap ""')
out_type = cmds.getAttr(cs + ".stickinessMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(cs + ".stickinessPerVertex") or []]
out_src = cmds.listConnections(cs + ".stickinessMap", plugs=True)
out_sel = cmds.ls(sl=True)
