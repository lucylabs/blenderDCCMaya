"""MEL: a global proc places N spheres on a circle (sin / cos / deg_to_rad) and groups them; the proc's string[] return"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_made = mel.eval(r"""
global proc string[] makeRing(int $n, float $rad)
{
    string $out[];
    for ($i = 0; $i < $n; $i++) {
        float $a = deg_to_rad(360.0 * $i / $n);
        string $s[] = `polySphere -r 0.25 -sx 6 -sy 4`;
        xform -ws -t ($rad * cos($a)) 1 ($rad * sin($a)) $s[0];
        $out[size($out)] = $s[0];
    }
    group -n "ringGrp" $out;
    return $out;
}
makeRing(6, 3.0);
""")
mel.eval("select -cl;")
