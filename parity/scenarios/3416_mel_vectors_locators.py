"""MEL: vector math (unit, cross, mag, scalar *) places locators; xform -t -ro"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

mel.eval(r"""{
vector $a = <<1, 2, 0>>;
vector $b = <<0, 1, 3>>;
vector $n = unit($a ^ $b);
vector $mid = ($a + $b) * 0.5;
string $l1[] = `spaceLocator -n "locA"`;
float $ax = $a.x; float $ay = $a.y; float $az = $a.z;
move -a $ax $ay $az locA;
spaceLocator -n "locB";
float $bx = $b.x; float $by = $b.y; float $bz = $b.z;
move -a $bx $by $bz locB;
spaceLocator -n "locN";
float $len = mag($a - $b);
vector $p = $mid + $n * $len;
float $px = $p.x; float $py = $p.y; float $pz = $p.z;
move -a $px $py $pz locN;
spaceLocator -n "locP";
xform -t 1 2 3 -ro 10 20 30 locP;
select -cl;
}""")
