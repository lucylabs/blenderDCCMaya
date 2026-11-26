"""Arnold attributes on camera shapes (persp and a new camera): aiTranslator, aperture / shutter / filtermap attributes, defaults and setAttr."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)


def ai_attrs(n):
    """The Arnold (ai*) attributes MtoA adds to Maya node ``n``: [names, {name: [type, value]}, keyable ai names]."""
    names = [a for a in (cmds.listAttr(n) or []) if a.startswith("ai")]
    values = {}
    for a in names:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return [names, values, [a for a in (cmds.listAttr(n, keyable=True) or []) if a.startswith("ai")]]

out_persp = ai_attrs("perspShape")
cam = cmds.camera()
out_cam = ai_attrs(cam[1])
cmds.setAttr(cam[1] + ".aiTranslator", "orthographic", type="string")
cmds.setAttr(cam[1] + ".aiShutterStart", 0.25)
cmds.setAttr(cam[1] + ".aiApertureSize", 0.5)
cmds.setAttr(cam[1] + ".aiEnableDOF", True)
out_cam_set = [cmds.getAttr(cam[1] + ".aiTranslator"), cmds.getAttr(cam[1] + ".aiShutterStart"),
               cmds.getAttr(cam[1] + ".aiApertureSize"), cmds.getAttr(cam[1] + ".aiEnableDOF")]
