"""MEL: arrays passed to procs by reference, string[] returns, sort / stringArrayRemoveDuplicates / stringArrayRemove / appendStringArray / clear"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_list = mel.eval(r"""
global proc addNames(string $list[], string $prefix, int $n)
{
    for ($i = 1; $i <= $n; $i++) $list[size($list)] = $prefix + $i;
}
global proc string[] lucyArrays()
{
    string $names[];
    addNames($names, "b", 2);
    addNames($names, "a", 3);
    string $more[] = {"a1", "z9"};
    appendStringArray($names, $more, 2);
    string $u[] = stringArrayRemoveDuplicates($names);
    $u = sort($u);
    $u = stringArrayRemove({"b2"}, $u);
    string $tmp[] = {"x"};
    clear $tmp;
    $u[size($u)] = size($tmp);
    for ($n in $u) if (gmatch($n, "a*")) polyCube -n ("arr_" + $n);
    return $u;
}
lucyArrays();
""")
mel.eval("select -cl;")
