"""MEL: catch / catchQuiet return values, eval of built command strings, nested backquotes"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_r = mel.eval(r"""
global proc int[] lucyCatch()
{
    int $r[];
    $r[0] = catchQuiet(`polyCube -n "okCube"`);
    $r[1] = catchQuiet(`setAttr "noSuchNode.tx" 1`);
    $r[2] = catch(`error "planned"`);
    string $cmd = "polySphere -r 2 -n " + "evalBall";
    eval $cmd;
    eval("move -a 0 3 0 evalBall");
    $r[3] = size(`ls -sl`);
    $r[4] = `objExists evalBall`;
    string $sl[] = `ls -sl`;
    string $c[] = `listRelatives -s $sl`;
    $r[5] = size($c);
    return $r;
}
lucyCatch();
""")
mel.eval("select -cl;")
