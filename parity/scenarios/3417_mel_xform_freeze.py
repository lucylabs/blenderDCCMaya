"""MEL: xform -ws -t / -ro / -piv / -cp, makeIdentity -apply true -t 1 -r 1 -s 1"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -w 2 -n "frozen";
xform -ws -t 1 2 3 -ro 0 45 0 frozen;
scale 2 1 1 frozen;
makeIdentity -apply true -t 1 -r 1 -s 1 -n 0 frozen;
polyCube -n "pivoted";
move 4 0 0 pivoted;
xform -piv 4 1 0 pivoted;
rotate -r 0 0 30 pivoted;
polySphere -n "centred";
move -r 0 2 0 centred.vtx[0:20];
xform -cp centred;
select -cl;
}""")
out_rp = mel.eval("xform -q -ws -rp centred")
