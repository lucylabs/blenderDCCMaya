"""UVUnstackShells / AlignUV from a script: the runtime commands' command strings (runTimeCommand -q -c), and whether
the UVs change with a face / UV / shell selection, or through their perform procs with explicit arguments."""
from mhelp import *
import maya.mel as mel
for rc in ("UVUnstackShells", "AlignUV"):
    show('rc_' + rc, cmds.runTimeCommand(rc, q=True, command=True))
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
        mel.eval(cmd); err = None
    except Exception as e:
        err = str(e)
    return dict(err=err, changed=uvs(c) != before, after=uvs(c), hist=cmds.listHistory(c))
for sel in ('.f[*]', '.map[*]', ''):
    show('unstack' + sel, unstack(sel, 'UVUnstackShells'))
def align(sel, cmd):
    new()
    c = cmds.polyPlane(n="box", sx=4, sy=1)[0]
    cmds.polyEditUV(c + ".map[6]", v=0.05)
    cmds.polyEditUV(c + ".map[8]", u=-0.04)
    before = uvs(c)
    cmds.select(c + sel)
    try:
        mel.eval(cmd); err = None
    except Exception as e:
        err = str(e)
    return dict(err=err, changed=uvs(c) != before, after=uvs(c))
show('align', align('.map[5:9]', 'AlignUV'))
