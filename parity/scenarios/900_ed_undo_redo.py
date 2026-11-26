"""Edit > Undo / Redo (undo, redo) of a move."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Undo', 'Edit/Redo']}

import maya.cmds as cmds

cmds.undoInfo(state=True)
c = cmds.polyCube(n="box")[0]
cmds.move(3, 0, 0, c)
cmds.move(0, 2, 0, c, relative=True)
cmds.undo()
out_after_undo = cmds.getAttr(c + ".translate")[0]
cmds.redo()
out_after_redo = cmds.getAttr(c + ".translate")[0]
