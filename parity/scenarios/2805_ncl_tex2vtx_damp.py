"""nCloth > Convert Texture to Vertex Map > Damp (nClothTextureMapToVtxMap dampMap ""): a black-grey-white V ramp on the nCloth.dampMap sampled at each vertex's UV into dampPerVertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Convert Texture to Vertex Map/Damp']}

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
cmds.connectAttr(r + ".outAlpha", cs + ".dampMap")
cmds.setAttr(cs + ".dampMapType", 2)
cmds.select(pl)
mel.eval('nClothTextureMapToVtxMap dampMap ""')
out_type = cmds.getAttr(cs + ".dampMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(cs + ".dampPerVertex") or []]
out_src = cmds.listConnections(cs + ".dampMap", plugs=True)
out_sel = cmds.ls(sl=True)
