"""MEL: for-in over ls -sl changes every selected object (string concatenation to plugs, setAttr, getAttr arithmetic)"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
for ($i = 0; $i < 5; $i++) { polyCube -n ("tile" + $i); move -a ($i * 1.2) 0 0 ("tile" + $i); }
select -r "tile*";
string $sel[] = `ls -sl -type "transform"`;
int $n = 0;
for ($o in $sel) {
    float $x = `getAttr ($o + ".translateX")`;
    setAttr ($o + ".translateY") ($x * $x * 0.25);
    setAttr ($o + ".rotateY") ($n * 18);
    $n++;
}
select -cl;
}""")
