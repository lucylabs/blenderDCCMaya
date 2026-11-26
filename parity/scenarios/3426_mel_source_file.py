"""MEL: source a .mel file (files/mel/lucy_ring.mel) and call its global proc"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_ring = mel.eval('source "/DATA/lucylabs/experiments/BlenderDCC/parity/files/mel/lucy_ring.mel"; lucyRing(5, 2.5);')
mel.eval("select -cl;")
