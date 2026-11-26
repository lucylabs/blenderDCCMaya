"""MEL: nested for loops build a named 3 x 4 grid of cubes, every other one taller"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
for ($r = 0; $r < 3; $r++) {
    for ($c = 0; $c < 4; $c++) {
        string $name = "cube_" + $r + "_" + $c;
        float $h = (($r + $c) % 2 == 0) ? 2.0 : 1.0;
        polyCube -w 0.8 -h $h -d 0.8 -n $name;
        move -a ($c * 1.5) ($h / 2) ($r * 1.5) $name;
    }
}
select -cl;
}""")
out_names = cmds.ls("cube_*", type="transform")
