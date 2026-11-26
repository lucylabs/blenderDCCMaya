"""Display > Object Display > Untemplate (toggle -state off -template) via UntemplateObject."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Display/Object Display/Untemplate']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
cmds.select(a)
mel.eval("TemplateObject")
out_on = cmds.getAttr(a + ".template")
mel.eval("UntemplateObject")
out_off = cmds.getAttr(a + ".template")
