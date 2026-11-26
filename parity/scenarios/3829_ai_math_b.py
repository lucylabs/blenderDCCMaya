"""Arnold aiMatrixInterpolate, aiMatrixMultiplyVector, aiMatrixTransform, aiMin, aiModulo, aiMultiply, aiNegate, aiNormalize, aiPow, aiRandom, aiReciprocal, aiSign, aiSqrt, aiSubtract, aiTrigo: shadingNode -asUtility; listAttr / keyable / getAttr type and value of every attribute, nodeType -inherited, getClassification, connections, selection."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)


def node_table(n):
    """Everything listAttr / getAttr / nodeType / getClassification / listConnections say about node ``n``."""
    t = cmds.nodeType(n)
    attrs = cmds.listAttr(n) or []
    values = {}
    for a in attrs:
        if "." in a:
            continue
        try:
            values[a] = [cmds.getAttr(n + "." + a, type=True), cmds.getAttr(n + "." + a)]
        except Exception:
            values[a] = "error"
    return {"name": n, "type": t, "inherited": cmds.nodeType(n, inherited=True),
            "classification": cmds.getClassification(t), "all": attrs,
            "keyable": cmds.listAttr(n, keyable=True), "values": values,
            "connections": cmds.listConnections(n, c=True, p=True)}

cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMatrixInterpolate", asUtility=True)
out_aiMatrixInterpolate = node_table(n)
out_aiMatrixInterpolate["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMatrixMultiplyVector", asUtility=True)
out_aiMatrixMultiplyVector = node_table(n)
out_aiMatrixMultiplyVector["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMatrixTransform", asUtility=True)
out_aiMatrixTransform = node_table(n)
out_aiMatrixTransform["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMin", asUtility=True)
out_aiMin = node_table(n)
out_aiMin["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiModulo", asUtility=True)
out_aiModulo = node_table(n)
out_aiModulo["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiMultiply", asUtility=True)
out_aiMultiply = node_table(n)
out_aiMultiply["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiNegate", asUtility=True)
out_aiNegate = node_table(n)
out_aiNegate["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiNormalize", asUtility=True)
out_aiNormalize = node_table(n)
out_aiNormalize["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiPow", asUtility=True)
out_aiPow = node_table(n)
out_aiPow["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiRandom", asUtility=True)
out_aiRandom = node_table(n)
out_aiRandom["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiReciprocal", asUtility=True)
out_aiReciprocal = node_table(n)
out_aiReciprocal["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSign", asUtility=True)
out_aiSign = node_table(n)
out_aiSign["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSqrt", asUtility=True)
out_aiSqrt = node_table(n)
out_aiSqrt["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiSubtract", asUtility=True)
out_aiSubtract = node_table(n)
out_aiSubtract["selection"] = cmds.ls(sl=True)
cmds.file(new=True, force=True)
n = cmds.shadingNode("aiTrigo", asUtility=True)
out_aiTrigo = node_table(n)
out_aiTrigo["selection"] = cmds.ls(sl=True)
