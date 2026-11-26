"""MEL: rename with tokenize / substitute / substring / toupper over ls -type transform"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "left_arm_geo";
polyCube -n "right_arm_geo";
polySphere -n "head_geo";
string $all[] = `ls -type "transform" "*_geo"`;
for ($n in $all) {
    string $parts[];
    int $k = `tokenize $n "_" $parts`;
    string $side = toupper(substring($parts[0], 1, 1));
    string $new = substitute("_geo$", $n, "_GEO");
    if ($k == 3) $new = $side + "_" + $parts[1] + "_mesh";
    rename $n $new;
}
select -cl;
}""")
out_names = sorted(cmds.ls(type="transform"))
