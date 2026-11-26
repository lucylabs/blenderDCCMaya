"""MEL: global variables seen by procs after `global` declarations, persisting between two mel.eval calls"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""
global int $gCount = 0;
global string $gMade[];
global proc lucyMake(string $kind)
{
    global int $gCount;
    global string $gMade[];
    $gCount++;
    string $r[];
    if ($kind == "cube") $r = `polyCube -n ("g" + $gCount)`;
    else $r = `polySphere -n ("g" + $gCount)`;
    $gMade[size($gMade)] = $r[0];
}
lucyMake("cube");
lucyMake("sphere");
""")
out_made = mel.eval(r"""
lucyMake("cube");
global proc string[] lucyGet() { global string $gMade[]; return $gMade; }
lucyGet();
""")
mel.eval("select -cl;")
