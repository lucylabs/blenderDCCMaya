"""MEL: parentConstraint -mo, pointConstraint -w, orientConstraint driving cubes"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "driver";
move 2 1 0 driver;
rotate 0 30 0 driver;
polySphere -n "rider";
move 2 3 0 rider;
parentConstraint -mo driver rider;
spaceLocator -n "tgtA"; move 0 0 4 tgtA;
spaceLocator -n "tgtB"; move 4 0 4 tgtB;
polyCone -n "between";
pointConstraint -w 1 tgtA between;
pointConstraint -w 3 tgtB between;
polyCube -n "aimer";
orientConstraint driver aimer;
move -r 0 0 1 driver;
select -cl;
}""")
