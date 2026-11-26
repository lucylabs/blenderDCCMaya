"""Render Settings defaults on a new scene: defaultResolution width / height / deviceAspectRatio / pixelAspect /
lockDeviceAspectRatio / dotsPerInch."""
PARITY = {"issues": [101, 345], "tol": {"out": 1e-5}}

import maya.cmds as cmds

out_res = {a: cmds.getAttr("defaultResolution." + a) for a in (
    "width", "height", "deviceAspectRatio", "pixelAspect", "lockDeviceAspectRatio", "dotsPerInch")}
