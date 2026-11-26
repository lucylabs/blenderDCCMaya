"""MEL: polySmooth -dv 1, delete -ch, polyTriangulate on another"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "smoothMe";
polySmooth -dv 1 smoothMe;
delete -ch smoothMe;
polyPlane -sx 2 -sy 2 -n "tris";
move 3 0 0 tris;
polyTriangulate tris;
select -cl;
}""")
