"""MEL: polyExtrudeFacet -ltz on a face list, polyBevel3 -f -sg -oaf on edges, polyEvaluate -v -f"""
PARITY = {'mel': True, 'skip': ['uvs'], 'notes': "UVs left out: polyBevel3 UVs are the kit's bevel (reported by 303_io_bevel_uv); this row checks the MEL command syntax and polyEvaluate's int[] result"}

import maya.cmds as cmds
import maya.mel as mel

out_counts = mel.eval(r"""
polyCube -w 4 -h 1 -d 4 -n "slab";
polyExtrudeFacet -ltz 1.5 slab.f[1];
polyCube -n "chamfer";
move -a 4 0 0 chamfer;
polyBevel3 -f 0.25 -sg 1 -oaf 1 chamfer.e[0:3];
global proc int[] lucyCounts() {
    int $c[];
    int $t[] = `polyEvaluate -v slab`;  $c[0] = $t[0];
    $t = `polyEvaluate -f slab`;  $c[1] = $t[0];
    $t = `polyEvaluate -v chamfer`;  $c[2] = $t[0];
    $t = `polyEvaluate -f chamfer`;  $c[3] = $t[0];
    return $c;
}
lucyCounts();
""")
mel.eval("select -cl;")
