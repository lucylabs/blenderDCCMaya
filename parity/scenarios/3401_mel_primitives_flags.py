"""MEL: polyCube / polySphere / polyCylinder / polyPlane / polyTorus with flags, then move / rotate / scale in command syntax"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -w 2 -h 3 -d 4 -sx 2 -sy 1 -sz 3 -n "box";
move -r 1 2 3 box;
rotate -r 10 20 30 box;
polySphere -r 1.5 -sx 12 -sy 8 -n "ball";
move -a -3 0 0 ball;
scale 1 2 1 ball;
polyCylinder -r 0.5 -h 4 -sx 10 -sy 2 -sc 1 -n "pipe";
setAttr "pipe.translateZ" 5;
polyPlane -w 6 -h 4 -sx 3 -sy 2 -n "floorPlane";
polyTorus -r 2 -sr 0.4 -sa 16 -sh 8 -n "ring";
setAttr ring.rotateX 90;
select -cl;
}""")
