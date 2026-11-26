"""Arnold > Utilities > Flush Caches (arnoldFlushCache -textures / -skydome / -quads / -selected_textures / -flushall): no scene change, returns nothing."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

out_ret = [cmds.arnoldFlushCache(textures=True), cmds.arnoldFlushCache(skydome=True),
           cmds.arnoldFlushCache(quads=True), cmds.arnoldFlushCache(flushall=True)]
out_nodes = sorted(n for n in cmds.ls() if n.startswith("defaultArnold"))
