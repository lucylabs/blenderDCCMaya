"""MEL: shadingNode -asShader, sets -renderable -noSurfaceShader -empty, connectAttr outColor, sets -e -forceElement on objects and a face range"""
PARITY = {'mel': True, 'dump': ['materials']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
polyCube -n "painted";
polySphere -n "plain";
move 3 0 0 plain;
string $red = `shadingNode -asShader lambert -n "redLam"`;
setAttr ($red + ".color") -type double3 1 0 0;
string $sg = `sets -renderable true -noSurfaceShader true -empty -name "redLamSG"`;
connectAttr -f ($red + ".outColor") ($sg + ".surfaceShader");
string $blue = `shadingNode -asShader blinn -n "blueBlinn"`;
setAttr ($blue + ".color") -type double3 0 0 1;
string $sg2 = `sets -renderable true -noSurfaceShader true -empty -name "blueBlinnSG"`;
connectAttr -f ($blue + ".outColor") ($sg2 + ".surfaceShader");
sets -e -forceElement $sg painted plain;
sets -e -forceElement $sg2 painted.f[0:1];
select -cl;
}""")
