"""Modify > Convert > Texture to Geometry (TextureToGeometry, default options) of a plane with an 8x8 checker file texture."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/Texture to Geometry']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
import struct, zlib
def _png(path, w=8, h=8):
    rows = b"".join(b"\x00" + b"".join(b"\xff\xff\xff" if (x // 4 + y // 4) % 2 else b"\x00\x00\x00" for x in range(w)) for y in range(h))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))
img = os.path.join(D, "checker8.png")
_png(img)
p = cmds.polyPlane(n="pl", w=2, h=2)[0]
m = cmds.shadingNode("lambert", asShader=True, n="mat")
f = cmds.shadingNode("file", asTexture=True, n="tex")
cmds.setAttr(f + ".fileTextureName", img, type="string")
cmds.connectAttr(f + ".outColor", m + ".color")
cmds.select(p)
cmds.hyperShade(assign=m)
cmds.select(p)
mel.eval("TextureToGeometry")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
