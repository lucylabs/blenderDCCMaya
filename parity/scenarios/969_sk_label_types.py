"""Skeleton > Joint Labelling > Label Root ... Foot Thumb (joint type attribute, one joint each)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Joint Labelling/Add Joint Labels/Label Root', 'Skeleton/Joint Labelling/Add Joint Labels/Label Hip', 'Skeleton/Joint Labelling/Add Joint Labels/Label Knee', 'Skeleton/Joint Labelling/Add Joint Labels/Label Foot', 'Skeleton/Joint Labelling/Add Joint Labels/Label Toe', 'Skeleton/Joint Labelling/Add Joint Labels/Label Spine', 'Skeleton/Joint Labelling/Add Joint Labels/Label Neck', 'Skeleton/Joint Labelling/Add Joint Labels/Label Head', 'Skeleton/Joint Labelling/Add Joint Labels/Label Collar', 'Skeleton/Joint Labelling/Add Joint Labels/Label Shoulder', 'Skeleton/Joint Labelling/Add Joint Labels/Label Elbow', 'Skeleton/Joint Labelling/Add Joint Labels/Label Hand', 'Skeleton/Joint Labelling/Add Joint Labels/Label Finger', 'Skeleton/Joint Labelling/Add Joint Labels/Label Thumb', 'Skeleton/Joint Labelling/Add Joint Labels/Label Index Finger', 'Skeleton/Joint Labelling/Add Joint Labels/Label Middle Finger', 'Skeleton/Joint Labelling/Add Joint Labels/Label Ring Finger', 'Skeleton/Joint Labelling/Add Joint Labels/Label Pinky Finger', 'Skeleton/Joint Labelling/Add Joint Labels/Label Extra Finger', 'Skeleton/Joint Labelling/Add Joint Labels/Label Big Toe', 'Skeleton/Joint Labelling/Add Joint Labels/Label Index Toe', 'Skeleton/Joint Labelling/Add Joint Labels/Label Middle Toe', 'Skeleton/Joint Labelling/Add Joint Labels/Label Ring Toe', 'Skeleton/Joint Labelling/Add Joint Labels/Label Pinky Toe', 'Skeleton/Joint Labelling/Add Joint Labels/Label Foot Thumb']}

import maya.cmds as cmds

types = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]
out_types = []
for i, t in enumerate(types):
    cmds.select(clear=True)
    j = cmds.joint(p=(i, 0, 0), n="lab%d" % i)
    cmds.setAttr(j + ".type", t)
    out_types.append(cmds.getAttr(j + ".type"))
cmds.select(clear=True)
