"""MEL: duplicate in a loop with -n, move -r offsets, setAttr scale from the index"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -w 1 -h 0.2 -d 2 -n "step0";
for ($i = 1; $i < 8; $i++) {
    string $d[] = `duplicate -n ("step" + $i) ("step" + ($i - 1))`;
    move -r 0 0.2 0 $d[0];
    rotate -r 0 15 0 $d[0];
    setAttr ($d[0] + ".scaleX") (1 + $i * 0.1);
}
select -cl;
}""")
