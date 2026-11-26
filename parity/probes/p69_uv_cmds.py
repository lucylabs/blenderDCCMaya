"""Which names behind Unstack Shells / Align are commands (whatIs), and texUnstackShells / alignUV called directly
with UV selections: do the UVs change?"""
from mhelp import *
import maya.mel as mel
for n in ("texUnstackShells", "alignUV", "texAlignShells", "polyAlignUV", "texLinearAlignUVs", "performUnstackShells",
          "performTextureViewAlignUVsOptions", "u3dLayout"):
    w = mel.eval('whatIs "%s"' % n)
    show('what_' + n, w.split(':')[0])
def uvs(c):
    return [round(x, 5) for x in cmds.polyEditUV(c + '.map[*]', q=True)]
def unstack(sel, cmd):
    new()
    a = cmds.polyPlane(n="p1", sx=1, sy=1)[0]
    b = cmds.polyPlane(n="p2", sx=1, sy=1)[0]
    cmds.move(2, 0, 0, b)
    c = cmds.polyUnite(a, b, n="box", ch=False)[0]
    before = uvs(c)
    cmds.select(c + sel)
    try:
        r = mel.eval(cmd); err = None
    except Exception as e:
        r = None; err = str(e)
    return dict(r=r, err=err, changed=uvs(c) != before, after=uvs(c), hist=cmds.listHistory(c))
for cmd in ('texUnstackShells 1', 'texUnstackShells 0', 'texUnstackShells'):
    for sel in ('.map[*]', '.f[*]'):
        show(cmd + sel, unstack(sel, cmd))
