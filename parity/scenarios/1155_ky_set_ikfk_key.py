"""Key > IK/FK Keys > Set IK/FK Key (SetIKFKKeyframe) on an IK handle at frame 1."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['joint_anim'], 'menu': ['Key/IK/FK Keys/Set IK/FK Key']}

import maya.cmds as cmds
import maya.mel as mel

cmds.select(clear=True)
ja = cmds.joint(n="ja", p=(0, 0, 0))
jb = cmds.joint(n="jb", p=(0, 2, 1))
jc = cmds.joint(n="jc", p=(0, 4, 0))
ikh = cmds.ikHandle(n="ikh", sj=ja, ee=jc)[0]
cmds.select(ikh)
mel.eval("SetIKFKKeyframe")
out_keyed = sorted(cmds.keyframe(ikh, q=True, name=True) or [])
out_joint_keyed = sorted(cmds.keyframe(jb, q=True, name=True) or [])
