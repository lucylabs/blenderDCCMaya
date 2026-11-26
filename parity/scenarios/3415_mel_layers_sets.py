"""MEL: createDisplayLayer -name -nr, setAttr layer .visibility / .displayType, sets -n with members, sets -add"""
PARITY = {'mel': True, 'dump': ['layers']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "propA"; polyCube -n "propB"; polySphere -n "propC";
select -r propA propB;
createDisplayLayer -name "propsLayer" -nr;
setAttr propsLayer.displayType 2;
select -cl;
createDisplayLayer -name "hiddenLayer" -empty;
editDisplayLayerMembers hiddenLayer propC;
setAttr hiddenLayer.visibility 0;
sets -n "keepSet" propA propC;
sets -add keepSet propB;
select -cl;
}""")
