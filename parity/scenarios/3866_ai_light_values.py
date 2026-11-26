"""aiAreaLight values: intensity / exposure / color / normalize / samples / spread / resolution / cast shadows, translate and rotate of its transform; aiSkyDomeLight with an aiPhysicalSky on color and format / resolution."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.utils

shape, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
cmds.setAttr(tr + ".translate", 0, 5, 2)
cmds.setAttr(tr + ".rotateX", -60)
cmds.setAttr(tr + ".scale", 2, 2, 2)
for a, v in (("intensity", 4.0), ("aiExposure", 3.0), ("aiNormalize", False), ("aiSamples", 3), ("aiSpread", 0.5),
             ("aiResolution", 256), ("aiCastShadows", False), ("aiCastVolumetricShadows", False),
             ("aiShadowDensity", 0.5), ("aiDiffuse", 0.8), ("aiSpecular", 0.6), ("aiSss", 0.4),
             ("aiIndirect", 0.9), ("aiVolume", 0.3), ("aiMaxBounces", 4), ("aiRoundness", 0.25), ("aiSoftEdge", 0.1)):
    cmds.setAttr(shape + "." + a, v)
cmds.setAttr(shape + ".color", 1.0, 0.8, 0.6)
cmds.setAttr(shape + ".aiShadowColor", 0.1, 0.0, 0.2)
out_area = {a: cmds.getAttr(shape + "." + a) for a in ("intensity", "aiExposure", "aiNormalize", "aiSamples",
                                                         "aiSpread", "aiResolution", "aiCastShadows", "color",
                                                         "aiShadowColor", "aiRoundness", "aiSoftEdge", "aiMaxBounces")}
out_xform = [cmds.getAttr(tr + ".translate"), cmds.getAttr(tr + ".rotate"), cmds.getAttr(tr + ".scale")]
dome, dtr = mtoa.utils.createLocator("aiSkyDomeLight", asLight=True)
sky = cmds.shadingNode("aiPhysicalSky", asTexture=True)
cmds.setAttr(sky + ".elevation", 30.0)
cmds.setAttr(sky + ".azimuth", 120.0)
cmds.setAttr(sky + ".turbidity", 4.0)
cmds.connectAttr(sky + ".outColor", dome + ".color")
cmds.setAttr(dome + ".format", 2)
cmds.setAttr(dome + ".resolution", 2048)
cmds.setAttr(dome + ".aiExposure", 1.0)
out_dome = [cmds.getAttr(dome + ".format"), cmds.getAttr(dome + ".resolution"), cmds.getAttr(dome + ".aiExposure"),
            cmds.listConnections(dome + ".color", p=True), cmds.getAttr(sky + ".elevation")]
