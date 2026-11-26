"""MEL: group / parent / duplicate -rr / listRelatives -c / xform -q -ws -t"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_q = mel.eval(r"""
polyCube -n "hullA";
polySphere -n "domeA";
move 0 2 0 domeA;
group -n "shipGrp" hullA domeA;
move 5 0 0 shipGrp;
{ string $d[] = `duplicate -rr hullA`;
  move -r 0 0 4 $d[0]; }
spaceLocator -n "marker";
parent marker hullA;
xform -os -t 0 1 0 marker;
global proc string[] lucyHier()
{
    string $r[] = `listRelatives -c shipGrp`;
    float $p[] = `xform -q -ws -t domeA`;
    for ($v in $p) $r[size($r)] = $v;
    return $r;
}
lucyHier();
""")
mel.eval("select -cl;")
