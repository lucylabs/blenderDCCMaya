"""Edit > Delete All by Type > Clips (DeleteAllClips) after making a clip."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Clips']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
ch = cmds.character(c + ".translateX", n="char1")
cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
mel.eval("DeleteAllClips")
out_all = cmds.clip(q=True, allClips=True)
