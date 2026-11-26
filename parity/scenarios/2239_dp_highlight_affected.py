"""Display > Animation > Highlight Affected (displayPref -displayAffected off, then on)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Animation/Highlight Affected']}

import maya.cmds as cmds

cmds.displayPref(displayAffected=False)
out_off = cmds.displayPref(q=True, displayAffected=True)
cmds.displayPref(displayAffected=True)
out_on = cmds.displayPref(q=True, displayAffected=True)
