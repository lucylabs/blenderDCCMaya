"""MEL: the python command returns Python values to MEL (int, string list)"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_r = mel.eval(r"""
global proc string[] lucyPy()
{
    string $r[];
    int $n = python("2 + 3");
    $r[0] = $n;
    string $names[] = python("['p' + str(i) for i in range(3)]");
    for ($s in $names) { polyCube -n $s; $r[size($r)] = $s; }
    return $r;
}
lucyPy();
""")
mel.eval("select -cl;")
