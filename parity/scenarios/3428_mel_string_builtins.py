"""MEL: string built-ins (match / gmatch / substitute / substituteAllString / strip / startsWith / endsWith / capitalizeString / stringToStringArray / stringArrayToString / plugAttr / basename)"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_s = mel.eval(r"""
global proc string[] lucyStr()
{
    string $r[];
    $r[size($r)] = match("[0-9]+", "pCube123.vtx[4]");
    $r[size($r)] = gmatch("pCube1", "p*1");
    $r[size($r)] = substitute("Cube", "pCubeCube1", "Sphere");
    $r[size($r)] = substituteAllString("a.b.c", ".", "_");
    $r[size($r)] = strip("  pad  ");
    $r[size($r)] = startsWith("joint12", "joint");
    $r[size($r)] = endsWith("arm_L", "_R");
    $r[size($r)] = capitalizeString("left");
    $r[size($r)] = stringArrayToString(stringToStringArray("a|b||c", "|"), ",");
    $r[size($r)] = plugAttr("node.t.tx");
    $r[size($r)] = plugNode("node.t.tx");
    $r[size($r)] = basename("/proj/scenes/shot_010.ma", ".ma");
    $r[size($r)] = dirname("/proj/scenes/shot_010.ma");
    $r[size($r)] = size("hello world");
    $r[size($r)] = substring("abcdef", 2, 4);
    $r[size($r)] = tolower("MiXeD");
    $r[size($r)] = strcmp("abc", "abd");
    $r[size($r)] = stringArrayFind("c", 0, {"a","b","c"});
    $r[size($r)] = stringArrayContains("b", {"a","b"});
    $r[size($r)] = encodeString("say \"hi\"");
    return $r;
}
lucyStr();
""")
