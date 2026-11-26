"""MEL: query flags and return types (getAttr compound, xform -q -m, nodeType, objectType, polyEvaluate, objExists, attributeQuery -ex)"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -w 2 -h 1 -d 3 -n "q1";
move 1 2 3 q1;
rotate 0 90 0 q1;
}""")
out_t = mel.eval("getAttr q1.t")
out_m = mel.eval("xform -q -ws -m q1")
out_type = mel.eval("nodeType q1")
out_stype = mel.eval("objectType q1Shape")
out_tri = mel.eval("polyEvaluate -t q1")
out_exist = mel.eval("objExists q1Shape")
out_attr = mel.eval("attributeQuery -node q1 -ex translateX")
out_bb = mel.eval("exactWorldBoundingBox q1")
mel.eval("select -cl;")
