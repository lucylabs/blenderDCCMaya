"""MEL: values, conversions and operators (float printing, int division, string +, vectors, matrices, compound assignment) as one string array"""
PARITY = {'mel': True}

import maya.cmds as cmds
import maya.mel as mel

out_values = mel.eval(r"""
global proc string[] lucyValues()
{
    string $r[];
    $r[size($r)] = 1.0/3;  $r[size($r)] = 2.0;  $r[size($r)] = 1e20;  $r[size($r)] = -0.0000123;
    $r[size($r)] = 123456789012.0;  $r[size($r)] = 12345.6789012;  $r[size($r)] = 0.1 + 0.2;
    int $i = 2.7;  $r[size($r)] = $i;
    int $j = "12abc";  $r[size($r)] = $j;
    $r[size($r)] = 7/2;  $r[size($r)] = -7/2;  $r[size($r)] = -7%3;  $r[size($r)] = 7.0/2;
    $r[size($r)] = "a" + 1.5;  $r[size($r)] = 1 + 2 + "a";  $r[size($r)] = "a" + 1 + 2;
    $r[size($r)] = <<1,2,3>> * <<4,5,6>>;  $r[size($r)] = <<1,0,0>> ^ <<0,1,0>>;  $r[size($r)] = 2 * <<1,2,3>>;
    vector $v = <<1,2,3>>;  $r[size($r)] = $v.y;  $r[size($r)] = -$v;
    $x = 5;  $x += 2.5;  $r[size($r)] = $x;
    int $z = 3;  $z *= 2.5;  $r[size($r)] = $z;
    float $f = 10;  $f /= 4;  $r[size($r)] = $f;
    string $s = "x";  $s += 3;  $r[size($r)] = $s;
    matrix $m[2][2] = <<1,2;3,4>>;  $r[size($r)] = $m[1][0];
    $r[size($r)] = ("x" == 0);  $r[size($r)] = (1 && "a");  $r[size($r)] = (3 > 2 ? "y" : "n");
    $r[size($r)] = (int)2.7;  $r[size($r)] = (string)2;  $r[size($r)] = true;
    $r[size($r)] = unit(<<3,4,0>>);  $r[size($r)] = mag(<<1,2,2>>);  $r[size($r)] = cross(<<0,1,0>>,<<0,0,1>>);
    $r[size($r)] = fmod(-7, 3);  $r[size($r)] = floor(-2.5);  $r[size($r)] = ceil(2.1);  $r[size($r)] = trunc(-2.7);
    $r[size($r)] = clamp(0, 1, 2.5);  $r[size($r)] = pow(2, 10);  $r[size($r)] = sqrt(2);  $r[size($r)] = abs(-3);
    $r[size($r)] = atan2(1, 1);  $r[size($r)] = hypot(3, 4);  $r[size($r)] = linstep(0, 10, 2.5);
    $r[size($r)] = smoothstep(0, 10, 2.5);  $r[size($r)] = min(1, 2.5);  $r[size($r)] = max(3, 2);
    return $r;
}
lucyValues();
""")
