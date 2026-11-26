"""nConstraint > Convert Vertex to Texture Map > Weight (nClothVtxMapToTextureMap 1 { "weightMap", "weight", "2", "" }) of per-vertex weight values (0, 0.05, ... 0.75)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nConstraint/Convert Vertex to Texture Map/Weight']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=3, sy=3)[0]
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl + ".vtx[0:3]")
mel.eval("nConstraintTransform")
nc = cmds.ls(type="nComponent")[0]
cmds.setAttr(nc + ".weightMapType", 1)
cmds.setAttr(nc + ".weightPerVertex", [0.05 * i for i in range(16)], type="doubleArray")
cmds.select(pl)
try:
    mel.eval('nClothVtxMapToTextureMap 1 { "weightMap", "weight", "2", "" }')
    out_err = False
except RuntimeError:
    out_err = True
out_type = cmds.getAttr(nc + ".weightMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(nc + ".weightPerVertex") or []]
out_src = cmds.listConnections(nc + ".weightMap", plugs=True)
out_sel = cmds.ls(sl=True)
out_files = sorted(cmds.ls(type="file"))
