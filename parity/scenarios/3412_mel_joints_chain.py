"""MEL: joint -p chain from a float array, joint -e -oj xyz -sao yup -ch, joint -q -p"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_pos = mel.eval(r"""{
select -cl;
float $pts[] = {0, 0, 0,  0, 3, 1,  0, 6, 0,  0, 8, 2};
for ($i = 0; $i < size($pts); $i += 3)
    joint -p $pts[$i] $pts[$i+1] $pts[$i+2] -n ("spine" + ($i / 3 + 1));
joint -e -oj xyz -sao yup -ch spine1;
select -cl;
joint -q -p -a spine3;
}""")
