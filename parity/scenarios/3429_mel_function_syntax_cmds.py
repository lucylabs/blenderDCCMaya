"""MEL: commands in function syntax (getAttr("..."), setAttr, xform(...)) and flags given as variables"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
string $c[] = polyCube("-n", "fnCube", "-w", 3);
setAttr("fnCube.translateX", 2.5);
string $flag = "-r";
move $flag 0 1 0 fnCube;
float $tx = getAttr("fnCube.translateX");
setAttr fnCube.translateZ ($tx * 2);
select -cl;
}""")
out_t = cmds.getAttr("fnCube.translate")
