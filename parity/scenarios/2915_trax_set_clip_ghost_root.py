"""Trax Editor > Edit > Set Clip Ghost Root (performSetOffsetObject; performSetHierarchyRoot;): char1 the current character, the box picked."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Trax Editor/Edit/Set Clip Ghost Root']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (12, 6), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
for t, v in ((1, 0), (24, 5)):
    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
ch = cmds.character(c + ".translateX", c + ".translateY", n="char1")
cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
sched = cmds.character(ch, q=True, scheduler=True)
mel.eval('setCurrentCharacters {"char1"}')
cmds.select(c)
mel.eval('performSetOffsetObject; performSetHierarchyRoot; ')
out_sched = sorted(cmds.clipSchedule(sched, q=True) or [])
out_clips = sorted(cmds.clip(q=True, allClips=True) or [])
out_x = [round(cmds.getAttr(c + ".translateX", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_y = [round(cmds.getAttr(c + ".translateY", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]
out_sel = cmds.ls(sl=True)
out_ghost = sorted(cmds.ls(type="clipToGhostData"))
out_gconn = sorted(cmds.listConnections(out_ghost[0], connections=True, plugs=True) or []) if out_ghost else []
