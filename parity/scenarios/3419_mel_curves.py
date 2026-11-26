"""MEL: curve -d 3 -p ... (multi-use flag), curve -d 1 -p, circle -nr -r -s"""
PARITY = {'mel': True, 'dump': ['nurbs']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
curve -d 3 -p 0 0 0 -p 1 2 0 -p 3 2 0 -p 4 0 0 -n "arcCurve";
curve -d 1 -p 0 0 0 -p 0 0 2 -p 2 0 2 -n "polyline";
circle -nr 0 1 0 -r 2 -s 12 -n "hoop";
move 0 3 0 hoop;
select -cl;
}""")
