"""MEL: select -r / -add / -tgl / -d, ls -sl, ls -type mesh, select -all"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "aa"; polyCube -n "bb"; polySphere -n "cc"; spaceLocator -n "dd";
select -r aa;
select -add bb cc;
select -tgl aa;
select -d cc;
select -add dd;
}""")
out_sel = mel.eval("ls -sl")
out_meshes = sorted(mel.eval('ls -type "mesh"'))
