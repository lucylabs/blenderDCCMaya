"""MEL: camera -fl / -ncp, pointLight -i, spotLight -ca -i, directionalLight, setAttr on the shapes"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
string $cam[] = `camera -fl 50 -ncp 0.5 -fcp 2000`;
rename $cam[0] "shotCam";
move 0 5 20 shotCam;
string $pl = `pointLight -i 2.5 -rgb 1 0.5 0.25`;
move 3 4 0 $pl;
string $sl = `spotLight -ca 45 -i 3`;
rotate -90 0 0 $sl;
move 0 10 0 $sl;
directionalLight -i 0.8;
select -cl;
}""")
