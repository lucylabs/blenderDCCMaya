"""Maya ASCII: custom attributes (double / long / bool / enum / string) keyed and connected between transforms"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

a = cmds.polyCube(n="ctrl")[0]
b = cmds.polySphere(n="follow")[0]
cmds.addAttr(a, ln="power", at="double", min=0, max=10, dv=2.5, k=True)
cmds.addAttr(a, ln="count", at="long", dv=3, k=True)
cmds.addAttr(a, ln="enabled", at="bool", dv=True, k=True)
cmds.addAttr(a, ln="label", dt="string")
cmds.setAttr(a + ".label", "hello", type="string")
cmds.setAttr(a + ".power", 7.5)
cmds.setKeyframe(a, at="power", t=1, v=1)
cmds.setKeyframe(a, at="power", t=10, v=9)
cmds.connectAttr(a + ".translateX", b + ".translateY")
cmds.setAttr(a + ".translateX", 2)
cmds.currentTime(5)
cmds.select(clear=True)
