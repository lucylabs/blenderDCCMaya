"""Workflow: scene housekeeping. Bevelled, moved props; delete history, freeze, rename with #, group, parent a
light-weight locator, put the group in a display layer, make a set of the props."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["layers"]}

import maya.cmds as cmds

props = []
for i in range(3):
    c = cmds.polyCube()[0]
    cmds.polyBevel3(c, fraction=0.2, offsetAsFraction=True, ch=1)
    cmds.move(i * 3, 0.5, 0, c)
    cmds.rotate(0, 15 * i, 0, c)
    props.append(c)
cmds.delete(props, constructionHistory=True)
cmds.makeIdentity(props, apply=True, t=1, r=1, s=1, n=0)
names = []
for p in props:
    names.append(cmds.rename(p, "crate_#"))
grp = cmds.group(names, n="crates_grp")
loc = cmds.spaceLocator(n="crates_ctrl")[0]
cmds.parent(grp, loc)
lay = cmds.createDisplayLayer(grp, name="props_layer", noRecurse=False)
s = cmds.sets(names, name="crates_set")
out_names = names
out_hist = [cmds.listHistory(n, pruneDagObjects=True) for n in names]
out_set = sorted(cmds.sets(s, q=True))
