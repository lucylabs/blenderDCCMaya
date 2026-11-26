"""Write the MEL parity scenarios 3400-3499: the same MEL run by maya.mel.eval in mayapy and in the kit's MEL
interpreter (kit/src/allset/mel). python3 tools/gen_mel.py"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, "..", "scenarios")
FILES = os.path.normpath(os.path.join(HERE, "..", "files", "mel"))

ROWS = []


def row(num, name, doc, body, parity=None):
    ROWS.append((num, name, doc, body, parity or {}))


row(3400, "mel_language_values", "MEL: values, conversions and operators (float printing, int division, string +, vectors, "
    "matrices, compound assignment) as one string array", r'''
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
''')

row(3401, "mel_primitives_flags", "MEL: polyCube / polySphere / polyCylinder / polyPlane / polyTorus with flags, "
    "then move / rotate / scale in command syntax", r'''
mel.eval(r"""
polyCube -w 2 -h 3 -d 4 -sx 2 -sy 1 -sz 3 -n "box";
move -r 1 2 3 box;
rotate -r 10 20 30 box;
polySphere -r 1.5 -sx 12 -sy 8 -n "ball";
move -a -3 0 0 ball;
scale 1 2 1 ball;
polyCylinder -r 0.5 -h 4 -sx 10 -sy 2 -sc 1 -n "pipe";
setAttr "pipe.translateZ" 5;
polyPlane -w 6 -h 4 -sx 3 -sy 2 -n "floorPlane";
polyTorus -r 2 -sr 0.4 -sa 16 -sh 8 -n "ring";
setAttr ring.rotateX 90;
select -cl;
""")
''')

row(3402, "mel_loop_grid", "MEL: nested for loops build a named 3 x 4 grid of cubes, every other one taller", r'''
mel.eval(r"""
for ($r = 0; $r < 3; $r++) {
    for ($c = 0; $c < 4; $c++) {
        string $name = "cube_" + $r + "_" + $c;
        float $h = (($r + $c) % 2 == 0) ? 2.0 : 1.0;
        polyCube -w 0.8 -h $h -d 0.8 -n $name;
        move -a ($c * 1.5) ($h / 2) ($r * 1.5) $name;
    }
}
select -cl;
""")
out_names = cmds.ls("cube_*", type="transform")
''')

row(3403, "mel_proc_ring_group", "MEL: a global proc places N spheres on a circle (sin / cos / deg_to_rad) and groups "
    "them; the proc's string[] return", r'''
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
''')

row(3404, "mel_string_rename", "MEL: rename with tokenize / substitute / substring / toupper over ls -type transform",
    r'''
mel.eval(r"""
polyCube -n "left_arm_geo";
polyCube -n "right_arm_geo";
polySphere -n "head_geo";
string $all[] = `ls -type "transform" "*_geo"`;
for ($n in $all) {
    string $parts[];
    int $k = `tokenize $n "_" $parts`;
    string $side = toupper(substring($parts[0], 1, 1));
    string $new = substitute("_geo$", $n, "_GEO");
    if ($k == 3) $new = $side + "_" + $parts[1] + "_mesh";
    rename $n $new;
}
select -cl;
""")
out_names = sorted(cmds.ls(type="transform"))
''')

row(3405, "mel_attrs_connect", "MEL: addAttr (double / long / bool / enum / string), setAttr with -type, connectAttr "
    "between transforms, getAttr results", r'''
out_vals = mel.eval(r"""
polyCube -n "ctrlBox";
polySphere -n "follower";
addAttr -ln "power" -at double -min 0 -max 10 -dv 2.5 -k 1 ctrlBox;
addAttr -ln "count" -at long -dv 3 -k 1 ctrlBox;
addAttr -ln "enabled" -at bool -dv 1 -k 1 ctrlBox;
addAttr -ln "mode" -at "enum" -en "low:mid:high" -k 1 ctrlBox;
addAttr -ln "label" -dt "string" ctrlBox;
setAttr ctrlBox.power 7.5;
setAttr ctrlBox.mode 2;
setAttr -type "string" ctrlBox.label "hello mel";
setAttr ctrlBox.translate 1 2 3;
connectAttr ctrlBox.translateX follower.translateY;
connectAttr ctrlBox.power follower.scaleX;
global proc float[] lucyAttrs()
{
    float $r[];
    $r[size($r)] = `getAttr ctrlBox.power`;
    $r[size($r)] = `getAttr ctrlBox.count`;
    $r[size($r)] = `getAttr ctrlBox.enabled`;
    $r[size($r)] = `getAttr ctrlBox.mode`;
    $r[size($r)] = `getAttr follower.translateY`;
    $r[size($r)] = `getAttr follower.scaleX`;
    $r[size($r)] = `isConnected ctrlBox.power follower.scaleX`;
    return $r;
}
lucyAttrs();
""")
out_label = mel.eval("getAttr ctrlBox.label")
mel.eval("select -cl;")
''')

row(3406, "mel_keyframes", "MEL: setKeyframe -t -v -at in a loop, keyframe -q -tc / -vc, currentTime", r'''
mel.eval(r"""
polyCube -n "bouncer";
for ($f = 1; $f <= 25; $f += 6) {
    float $y = abs(sin(deg_to_rad($f * 15.0))) * 4;
    setKeyframe -t $f -v $y -at "translateY" bouncer;
    setKeyframe -t $f -v ($f * 0.5) -at "translateX" bouncer;
}
setKeyframe -t 10 -v 45 -at "rotateZ" bouncer;
setKeyframe -t 20 -v 90 -at "rotateZ" bouncer;
currentTime 13;
select -cl;
""")
out_times = mel.eval("keyframe -q -tc bouncer.translateY")
out_values = mel.eval("keyframe -q -vc bouncer.translateY")
out_count = mel.eval("keyframe -q -kc bouncer.rotateZ")
''')

row(3407, "mel_hierarchy", "MEL: group / parent / duplicate -rr / listRelatives -c / xform -q -ws -t", r'''
out_q = mel.eval(r"""
polyCube -n "hullA";
polySphere -n "domeA";
move 0 2 0 domeA;
group -n "shipGrp" hullA domeA;
move 5 0 0 shipGrp;
{ string $d[] = `duplicate -rr hullA`;
  move -r 0 0 4 $d[0]; }
spaceLocator -n "marker";
parent marker hullA;
xform -os -t 0 1 0 marker;
global proc string[] lucyHier()
{
    string $r[] = `listRelatives -c shipGrp`;
    float $p[] = `xform -q -ws -t domeA`;
    for ($v in $p) $r[size($r)] = $v;
    return $r;
}
lucyHier();
""")
mel.eval("select -cl;")
''')

row(3408, "mel_select_ls", "MEL: select -r / -add / -tgl / -d, ls -sl, ls -type mesh, select -all", r'''
mel.eval(r"""
polyCube -n "aa"; polyCube -n "bb"; polySphere -n "cc"; spaceLocator -n "dd";
select -r aa;
select -add bb cc;
select -tgl aa;
select -d cc;
select -add dd;
""")
out_sel = mel.eval("ls -sl")
out_meshes = sorted(mel.eval('ls -type "mesh"'))
''')

row(3409, "mel_extrude_bevel", "MEL: polyExtrudeFacet -ltz on a face list, polyBevel3 -f -sg -oaf on edges, "
    "polyEvaluate -v -f", r'''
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
''', {"skip": ["uvs"], "notes": "UVs left out: polyBevel3 UVs are the kit's bevel (reported by 303_io_bevel_uv); "
         "this row checks the MEL command syntax and polyEvaluate's int[] result"})

row(3410, "mel_switch_while", "MEL: switch / case with fall-through and default, while and do-while loops pick "
    "which primitive each step makes", r'''
mel.eval(r"""
string $kinds[] = {"cube", "sphere", "cone", "other", "cube"};
int $i = 0;
while ($i < size($kinds)) {
    string $n = "shape" + $i;
    switch ($kinds[$i]) {
        case "cube":
            polyCube -n $n;
            break;
        case "sphere":
            polySphere -n $n;
            break;
        case "cone":
            polyCone -n $n;
            setAttr ($n + ".rotateZ") 180;
            break;
        default:
            spaceLocator -n $n;
    }
    move -a ($i * 2) 0 0 $n;
    $i++;
}
int $k = 0;
do {
    setAttr ("shape" + $k + ".translateY") ($k * 0.5);
    $k += 2;
} while ($k < 5);
select -cl;
""")
''')

row(3411, "mel_catch_eval", "MEL: catch / catchQuiet return values, eval of built command strings, nested backquotes",
    r'''
out_r = mel.eval(r"""
global proc int[] lucyCatch()
{
    int $r[];
    $r[0] = catchQuiet(`polyCube -n "okCube"`);
    $r[1] = catchQuiet(`setAttr "noSuchNode.tx" 1`);
    $r[2] = catch(`error "planned"`);
    string $cmd = "polySphere -r 2 -n " + "evalBall";
    eval $cmd;
    eval("move -a 0 3 0 evalBall");
    $r[3] = size(`ls -sl`);
    $r[4] = `objExists evalBall`;
    string $sl[] = `ls -sl`;
    string $c[] = `listRelatives -s $sl`;
    $r[5] = size($c);
    return $r;
}
lucyCatch();
""")
mel.eval("select -cl;")
''')

row(3412, "mel_joints_chain", "MEL: joint -p chain from a float array, joint -e -oj xyz -sao yup -ch, joint -q -p",
    r'''
out_pos = mel.eval(r"""
select -cl;
float $pts[] = {0, 0, 0,  0, 3, 1,  0, 6, 0,  0, 8, 2};
for ($i = 0; $i < size($pts); $i += 3)
    joint -p $pts[$i] $pts[$i+1] $pts[$i+2] -n ("spine" + ($i / 3 + 1));
joint -e -oj xyz -sao yup -ch spine1;
select -cl;
joint -q -p -a spine3;
""")
''')

row(3413, "mel_camera_lights", "MEL: camera -fl / -ncp, pointLight -i, spotLight -ca -i, directionalLight, "
    "setAttr on the shapes", r'''
mel.eval(r"""
string $cam[] = `camera -fl 50 -ncp 0.5 -fcp 2000`;
rename $cam[0] "shotCam";
move 0 5 20 shotCam;
string $pl = `pointLight -i 2.5 -rgb 1 0.5 0.25`;
move 3 4 0 $pl;
string $sl = `spotLight -ca 45 -i 3`;
rotate -90 0 0 $sl;
move 0 10 0 $sl;
directionalLight -i 0.8;
select -cl;
""")
''', {"dump": []})

row(3414, "mel_materials", "MEL: shadingNode -asShader, sets -renderable -noSurfaceShader -empty, connectAttr "
    "outColor, sets -e -forceElement on objects and a face range", r'''
mel.eval(r"""
polyCube -n "painted";
polySphere -n "plain";
move 3 0 0 plain;
string $red = `shadingNode -asShader lambert -n "redLam"`;
setAttr ($red + ".color") -type double3 1 0 0;
string $sg = `sets -renderable true -noSurfaceShader true -empty -name "redLamSG"`;
connectAttr -f ($red + ".outColor") ($sg + ".surfaceShader");
string $blue = `shadingNode -asShader blinn -n "blueBlinn"`;
setAttr ($blue + ".color") -type double3 0 0 1;
string $sg2 = `sets -renderable true -noSurfaceShader true -empty -name "blueBlinnSG"`;
connectAttr -f ($blue + ".outColor") ($sg2 + ".surfaceShader");
sets -e -forceElement $sg painted plain;
sets -e -forceElement $sg2 painted.f[0:1];
select -cl;
""")
''', {"dump": ["materials"]})

row(3415, "mel_layers_sets", "MEL: createDisplayLayer -name -nr, setAttr layer .visibility / .displayType, sets -n "
    "with members, sets -add", r'''
mel.eval(r"""
polyCube -n "propA"; polyCube -n "propB"; polySphere -n "propC";
select -r propA propB;
createDisplayLayer -name "propsLayer" -nr;
setAttr propsLayer.displayType 2;
select -cl;
createDisplayLayer -name "hiddenLayer" -empty;
editDisplayLayerMembers hiddenLayer propC;
setAttr hiddenLayer.visibility 0;
sets -n "keepSet" propA propC;
sets -add keepSet propB;
select -cl;
""")
''', {"dump": ["layers"]})

row(3416, "mel_vectors_locators", "MEL: vector math (unit, cross, mag, scalar *) places locators; xform -t -ro",
    r'''
mel.eval(r"""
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
""")
''')

row(3417, "mel_xform_freeze", "MEL: xform -ws -t / -ro / -piv / -cp, makeIdentity -apply true -t 1 -r 1 -s 1", r'''
mel.eval(r"""
polyCube -w 2 -n "frozen";
xform -ws -t 1 2 3 -ro 0 45 0 frozen;
scale 2 1 1 frozen;
makeIdentity -apply true -t 1 -r 1 -s 1 -n 0 frozen;
polyCube -n "pivoted";
move 4 0 0 pivoted;
xform -piv 4 1 0 pivoted;
rotate -r 0 0 30 pivoted;
polySphere -n "centred";
move -r 0 2 0 centred.vtx[0:20];
xform -cp centred;
select -cl;
""")
out_rp = mel.eval("xform -q -ws -rp centred")
''')

row(3418, "mel_arrays_procs", "MEL: arrays passed to procs by reference, string[] returns, sort / "
    "stringArrayRemoveDuplicates / stringArrayRemove / appendStringArray / clear", r'''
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
''')

row(3419, "mel_curves", "MEL: curve -d 3 -p ... (multi-use flag), curve -d 1 -p, circle -nr -r -s", r'''
mel.eval(r"""
curve -d 3 -p 0 0 0 -p 1 2 0 -p 3 2 0 -p 4 0 0 -n "arcCurve";
curve -d 1 -p 0 0 0 -p 0 0 2 -p 2 0 2 -n "polyline";
circle -nr 0 1 0 -r 2 -s 12 -n "hoop";
move 0 3 0 hoop;
select -cl;
""")
''', {"dump": ["nurbs"]})

row(3420, "mel_constraints", "MEL: parentConstraint -mo, pointConstraint -w, orientConstraint driving cubes", r'''
mel.eval(r"""
polyCube -n "driver";
move 2 1 0 driver;
rotate 0 30 0 driver;
polySphere -n "rider";
move 2 3 0 rider;
parentConstraint -mo driver rider;
spaceLocator -n "tgtA"; move 0 0 4 tgtA;
spaceLocator -n "tgtB"; move 4 0 4 tgtB;
polyCone -n "between";
pointConstraint -w 1 tgtA between;
pointConstraint -w 3 tgtB between;
polyCube -n "aimer";
orientConstraint driver aimer;
move -r 0 0 1 driver;
select -cl;
""")
''')

row(3421, "mel_duplicate_offsets", "MEL: duplicate in a loop with -n, move -r offsets, setAttr scale from the index",
    r'''
mel.eval(r"""
polyCube -w 1 -h 0.2 -d 2 -n "step0";
for ($i = 1; $i < 8; $i++) {
    string $d[] = `duplicate -n ("step" + $i) ("step" + ($i - 1))`;
    move -r 0 0.2 0 $d[0];
    rotate -r 0 15 0 $d[0];
    setAttr ($d[0] + ".scaleX") (1 + $i * 0.1);
}
select -cl;
""")
''')

row(3422, "mel_query_results", "MEL: query flags and return types (getAttr compound, xform -q -m, nodeType, "
    "objectType, polyEvaluate, objExists, attributeQuery -ex)", r'''
mel.eval(r"""
polyCube -w 2 -h 1 -d 3 -n "q1";
move 1 2 3 q1;
rotate 0 90 0 q1;
""")
out_t = mel.eval("getAttr q1.t")
out_m = mel.eval("xform -q -ws -m q1")
out_type = mel.eval("nodeType q1")
out_stype = mel.eval("objectType q1Shape")
out_tri = mel.eval("polyEvaluate -t q1")
out_exist = mel.eval("objExists q1Shape")
out_attr = mel.eval("attributeQuery -node q1 -ex translateX")
out_bb = mel.eval("exactWorldBoundingBox q1")
mel.eval("select -cl;")
''')

row(3423, "mel_for_in_selection", "MEL: for-in over ls -sl changes every selected object (string concatenation to "
    "plugs, setAttr, getAttr arithmetic)", r'''
mel.eval(r"""
for ($i = 0; $i < 5; $i++) { polyCube -n ("tile" + $i); move -a ($i * 1.2) 0 0 ("tile" + $i); }
select -r "tile*";
string $sel[] = `ls -sl -type "transform"`;
int $n = 0;
for ($o in $sel) {
    float $x = `getAttr ($o + ".translateX")`;
    setAttr ($o + ".translateY") ($x * $x * 0.25);
    setAttr ($o + ".rotateY") ($n * 18);
    $n++;
}
select -cl;
""")
''')

row(3424, "mel_smooth_delete_history", "MEL: polySmooth -dv 1, delete -ch, polyTriangulate on another", r'''
mel.eval(r"""
polyCube -n "smoothMe";
polySmooth -dv 1 smoothMe;
delete -ch smoothMe;
polyPlane -sx 2 -sy 2 -n "tris";
move 3 0 0 tris;
polyTriangulate tris;
select -cl;
""")
''')

row(3425, "mel_global_vars", "MEL: global variables seen by procs after `global` declarations, persisting between "
    "two mel.eval calls", r'''
mel.eval(r"""
global int $gCount = 0;
global string $gMade[];
global proc lucyMake(string $kind)
{
    global int $gCount;
    global string $gMade[];
    $gCount++;
    string $r[];
    if ($kind == "cube") $r = `polyCube -n ("g" + $gCount)`;
    else $r = `polySphere -n ("g" + $gCount)`;
    $gMade[size($gMade)] = $r[0];
}
lucyMake("cube");
lucyMake("sphere");
""")
out_made = mel.eval(r"""
lucyMake("cube");
global proc string[] lucyGet() { global string $gMade[]; return $gMade; }
lucyGet();
""")
mel.eval("select -cl;")
''')

row(3426, "mel_source_file", "MEL: source a .mel file (files/mel/lucy_ring.mel) and call its global proc", r'''
out_ring = mel.eval('source "%s/lucy_ring.mel"; lucyRing(5, 2.5);')
mel.eval("select -cl;")
''' % FILES)

row(3427, "mel_python_command", "MEL: the python command returns Python values to MEL (int, string list)", r'''
out_r = mel.eval(r"""
global proc string[] lucyPy()
{
    string $r[];
    int $n = python("2 + 3");
    $r[0] = $n;
    string $names[] = python("['p' + str(i) for i in range(3)]");
    for ($s in $names) { polyCube -n $s; $r[size($r)] = $s; }
    return $r;
}
lucyPy();
""")
mel.eval("select -cl;")
''')

row(3428, "mel_string_builtins", "MEL: string built-ins (match / gmatch / substitute / substituteAllString / strip / "
    "startsWith / endsWith / capitalizeString / stringToStringArray / stringArrayToString / plugAttr / basename)",
    r'''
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
''')

row(3429, "mel_function_syntax_cmds", "MEL: commands in function syntax (getAttr(\"...\"), setAttr, xform(...)) and "
    "flags given as variables", r'''
mel.eval(r"""
string $c[] = polyCube("-n", "fnCube", "-w", 3);
setAttr("fnCube.translateX", 2.5);
string $flag = "-r";
move $flag 0 1 0 fnCube;
float $tx = getAttr("fnCube.translateX");
setAttr fnCube.translateZ ($tx * 2);
select -cl;
""")
out_t = cmds.getAttr("fnCube.translate")
''')


HEAD = '''"""%s"""
PARITY = %r

import maya.cmds as cmds
import maya.mel as mel
'''


def _scoped(body):
    """MEL without procs runs in a { } block: its variables are local (mayapy keeps top-level MEL variables for the
    whole session, across scenarios)."""
    if "global proc" in body or 'mel.eval(r"""' not in body:
        return body
    return body.replace('mel.eval(r"""', 'mel.eval(r"""{', 1).replace('\n""")', '\n}""")', 1)


def main():
    for num, name, doc, body, parity in ROWS:
        body = _scoped(body)
        p = dict({"mel": True}, **parity)
        if p.get("dump") == []:
            del p["dump"]
        path = os.path.join(SC, "%d_%s.py" % (num, name))
        with open(path, "w") as fh:
            fh.write(HEAD % (doc, p) + body)
    print(len(ROWS), "scenarios")


if __name__ == "__main__":
    main()
