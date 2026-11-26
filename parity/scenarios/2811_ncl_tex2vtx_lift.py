"""nCloth > Convert Texture to Vertex Map > Lift (nClothTextureMapToVtxMap liftMap ""): a black-grey-white V ramp on the nCloth.liftMap sampled at each vertex's UV into liftPerVertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Convert Texture to Vertex Map/Lift']}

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
cmds.connectAttr(r + ".outAlpha", cs + ".liftMap")
cmds.setAttr(cs + ".liftMapType", 2)
cmds.select(pl)
mel.eval('nClothTextureMapToVtxMap liftMap ""')
out_type = cmds.getAttr(cs + ".liftMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(cs + ".liftPerVertex") or []]
out_src = cmds.listConnections(cs + ".liftMap", plugs=True)
out_sel = cmds.ls(sl=True)
