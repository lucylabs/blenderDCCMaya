"""Keys on Arnold attributes: setKeyframe of aiAreaLightShape1.intensity / exposure and aiStandardSurface1.baseColor / specularRoughness (animCurve nodes), values at frames, keyframe -q."""
PARITY = {'todo': "keys on Arnold node attributes (setKeyframe / keyframe / getAttr -t on an Arnold light's intensity / exposure and a shader's colour: animCurve nodes driving the kit's Arnold values)"}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.utils

shape, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
sh = cmds.shadingNode("aiStandardSurface", asShader=True)
for t, v in ((1, 1.0), (10, 5.0)):
    cmds.setKeyframe(shape, attribute="intensity", t=t, v=v)
    cmds.setKeyframe(shape, attribute="exposure", t=t, v=v / 5.0)
    cmds.setKeyframe(sh, attribute="specularRoughness", t=t, v=v / 10.0)
cmds.setAttr(sh + ".baseColor", 1, 0, 0)
cmds.setKeyframe(sh, attribute="baseColor", t=1)
cmds.setAttr(sh + ".baseColor", 0, 0, 1)
cmds.setKeyframe(sh, attribute="baseColor", t=10)
out_curves = sorted(cmds.ls(type="animCurve"))
out_keys = [cmds.keyframe(shape + ".intensity", q=True, tc=True), cmds.keyframe(shape + ".intensity", q=True, vc=True),
            cmds.keyframe(sh + ".specularRoughness", q=True, vc=True)]
out_at5 = [round(cmds.getAttr(shape + ".intensity", t=5), 4), round(cmds.getAttr(sh + ".specularRoughness", t=5), 4),
           [round(x, 4) for x in cmds.getAttr(sh + ".baseColor", t=5)[0]]]
out_conns = cmds.listConnections(sh, c=True, p=True, s=True, d=False)
