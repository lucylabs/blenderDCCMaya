"""nCloth > Convert Vertex to Texture Map > Wrinkle (nClothVtxMapToTextureMap 1 { "wrinkleMap", "wrinkle", "0", "" }) of per-vertex wrinkle values (0, 0.05, ... 0.75)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nCloth/Convert Vertex to Texture Map/Wrinkle']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=3, sy=3)[0]
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.setAttr(cs + ".wrinkleMapType", 1)
cmds.setAttr(cs + ".wrinklePerVertex", [0.05 * i for i in range(16)], type="doubleArray")
cmds.select(pl)
try:
    mel.eval('nClothVtxMapToTextureMap 1 { "wrinkleMap", "wrinkle", "0", "" }')
    out_err = False
except RuntimeError:
    out_err = True
out_type = cmds.getAttr(cs + ".wrinkleMapType")
out_pv = [round(v, 4) for v in cmds.getAttr(cs + ".wrinklePerVertex") or []]
out_src = cmds.listConnections(cs + ".wrinkleMap", plugs=True)
out_sel = cmds.ls(sl=True)
out_files = sorted(cmds.ls(type="file"))
