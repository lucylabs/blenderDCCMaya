"""MEL: addAttr (double / long / bool / enum / string), setAttr with -type, connectAttr between transforms, getAttr results"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_vals = mel.eval(r"""
polyCube -n "ctrlBox";
polySphere -n "follower";
addAttr -ln "power" -at double -min 0 -max 10 -dv 2.5 -k 1 ctrlBox;
addAttr -ln "count" -at long -dv 3 -k 1 ctrlBox;
addAttr -ln "enabled" -at bool -dv 1 -k 1 ctrlBox;
addAttr -ln "mode" -at "enum" -en "low:mid:high" -k 1 ctrlBox;
addAttr -ln "label" -dt "string" ctrlBox;
setAttr ctrlBox.power 7.5;
setAttr ctrlBox.mode 2;
setAttr -type "string" ctrlBox.label "hello mel";
setAttr ctrlBox.translate 1 2 3;
connectAttr ctrlBox.translateX follower.translateY;
connectAttr ctrlBox.power follower.scaleX;
global proc float[] lucyAttrs()
{
    float $r[];
    $r[size($r)] = `getAttr ctrlBox.power`;
    $r[size($r)] = `getAttr ctrlBox.count`;
    $r[size($r)] = `getAttr ctrlBox.enabled`;
    $r[size($r)] = `getAttr ctrlBox.mode`;
    $r[size($r)] = `getAttr follower.translateY`;
    $r[size($r)] = `getAttr follower.scaleX`;
    $r[size($r)] = `isConnected ctrlBox.power follower.scaleX`;
    return $r;
}
lucyAttrs();
""")
out_label = mel.eval("getAttr ctrlBox.label")
mel.eval("select -cl;")
