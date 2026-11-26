"""nConstraint > Convert Texture to Vertex Map > Glue Strength (nComponentTextureMapToVtxMap glueStrengthMap): a black-grey-white V ramp on nComponent.glueStrengthMap sampled at each vertex's UV into glueStrengthPerVertex."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Convert Texture to Vertex Map/Glue Strength']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=3, sy=3)[0]
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl + ".vtx[0:3]")
mel.eval("nConstraintTransform")
nc = cmds.ls(type="nComponent")[0]
r = cmds.shadingNode("ramp", asTexture=True, n="rmp")
for i, (p, c) in enumerate(((0.0, 0.0), (0.5, 0.2), (1.0, 1.0))):
    cmds.setAttr(r + ".colorEntryList[%d].position" % i, p)
    cmds.setAttr(r + ".colorEntryList[%d].color" % i, c, c, c, type="double3")
cmds.setAttr(r + ".alphaIsLuminance", 1)
cmds.connectAttr(r + ".outAlpha", nc + ".glueStrengthMap")
cmds.setAttr(nc + ".glueStrengthMapType", 2)
cmds.select(pl)
mel.eval('nComponentTextureMapToVtxMap glueStrengthMap')
out_type = cmds.getAttr(nc + ".glueStrengthMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(nc + ".glueStrengthPerVertex") or []]
out_src = cmds.listConnections(nc + ".glueStrengthMap", plugs=True)
out_sel = cmds.ls(sl=True)
