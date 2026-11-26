"""MEL: switch / case with fall-through and default, while and do-while loops pick which primitive each step makes"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
string $kinds[] = {"cube", "sphere", "cone", "other", "cube"};
int $i = 0;
while ($i < size($kinds)) {
    string $n = "shape" + $i;
    switch ($kinds[$i]) {
        case "cube":
            polyCube -n $n;
            break;
        case "sphere":
            polySphere -n $n;
            break;
        case "cone":
            polyCone -n $n;
            setAttr ($n + ".rotateZ") 180;
            break;
        default:
            spaceLocator -n $n;
    }
    move -a ($i * 2) 0 0 $n;
    $i++;
}
int $k = 0;
do {
    setAttr ("shape" + $k + ".translateY") ($k * 0.5);
    $k += 2;
} while ($k < 5);
select -cl;
}""")
