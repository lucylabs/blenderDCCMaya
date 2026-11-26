"""Effects > Fire: where group1's (fire direction rig) rotate pivot comes from: vary the burning object's size,
position, pivot and type; print group1's rp/sp (world and object) and its children's bounding boxes."""
from mhelp import *
import maya.mel as mel
def run(tag, mk):
    new(); s = mk(); cmds.select(s); mel.eval("Fire")
    d = dict(rp=cmds.xform('group1', q=True, ws=True, rp=True), sp=cmds.xform('group1', q=True, ws=True, sp=True),
             rpo=cmds.getAttr('group1.rotatePivot')[0], rpt=cmds.getAttr('group1.rotatePivotTranslate')[0],
             bb=cmds.exactWorldBoundingBox('group1'), kids=cmds.listRelatives('group1', c=True),
             kbb={k: cmds.exactWorldBoundingBox(k) for k in cmds.listRelatives('group1', c=True)})
    show(tag, d)
run('sphere', lambda: cmds.polySphere()[0])
run('sphere_r3', lambda: cmds.polySphere(r=3)[0])
def mv():
    s = cmds.polySphere()[0]; cmds.move(5, 2, -1, s); return s
run('sphere_moved', mv)
def mvp():
    s = cmds.polySphere()[0]; cmds.move(5, 2, -1, s + '.scalePivot', s + '.rotatePivot'); return s
run('sphere_pivot', mvp)
run('cube', lambda: cmds.polyCube(w=4, h=1, d=1)[0])
