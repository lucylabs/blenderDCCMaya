"""nCloth > Convert Texture to Vertex Map > Deformability (nClothTextureMapToVtxMap deformMap ""): a black-grey-white V ramp on the nCloth.deformMap sampled at each vertex's UV into deformPerVertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Convert Texture to Vertex Map/Deformability']}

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
cmds.connectAttr(r + ".outAlpha", cs + ".deformMap")
cmds.setAttr(cs + ".deformMapType", 2)
cmds.select(pl)
mel.eval('nClothTextureMapToVtxMap deformMap ""')
out_type = cmds.getAttr(cs + ".deformMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(cs + ".deformPerVertex") or []]
out_src = cmds.listConnections(cs + ".deformMap", plugs=True)
out_sel = cmds.ls(sl=True)
