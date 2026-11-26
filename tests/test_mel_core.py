"""MEL language core (kit/src/allset/mel): values, operators, control flow, procs, built-ins, command syntax on the
kit's maya.cmds look-alike, maya.mel for Python, the Command Line MEL mode and the Script Editor's MEL tab.
Expected values from Maya 2027.3 (mayapy maya.mel.eval)."""

import os
import tempfile
from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'
runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
mel = import_module(kit.MODULE + ".mel")
maya_mel = import_module(kit.MODULE + ".mel.maya_mel")


def _new():
    runner.reset()
    mel.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _probe(pre, expr):
    src = 'global proc string __probe() { %s string $__r = %s; return $__r; } __probe();' % (pre, expr)
    return maya_mel.mel_eval(src)


# (statements, expression, Maya's string result)
CASES = [
    ('', '1.0/3', '0.3333333333'), ('', '2.0', '2'), ('', '1e20', '1e+20'), ('', '-0.0000123', '-1.23e-05'),
    ('', '<<1,2.5,3>>', '1 2.5 3'), ('int $i = 2.7;', '$i', '2'), ('int $i = -2.7;', '$i', '-2'),
    ('int $i = "12abc";', '$i', '12'), ('float $f = "abc";', '$f', '0'), ('', '7/2', '3'), ('', '-7/2', '-3'),
    ('', '-7%3', '-1'), ('', '7.0/2', '3.5'), ('', '"a" + 1.5', 'a1.5'), ('', '1.5 + "2"', '1.52'),
    ('', '<<1,2,3>> * <<4,5,6>>', '32'), ('', '<<1,0,0>> ^ <<0,1,0>>', '0 0 1'), ('', '2 * <<1,2,3>>', '2 4 6'),
    ('vector $v = <<1,2,3>>;', '$v.y', '2'), ('$x = 5; $x += 2.5;', '$x', '7'), ('int $z3 = 3; $z3 *= 2.5;', '$z3', '6'),
    ('string $e = "x"; $e += 3;', '$e', 'x3'), ('', '"x" == 0', '0'), ('', '1 && "a"', '0'),
    ('matrix $m[2][2] = <<1,2;3,4>>;', '$m[1][0]', '3'),
    ('string $sw = "b"; int $res = 0; switch($sw) { case "a": $res = 1; break; case "b": $res = 2; '
     'case "c": $res += 10; break; default: $res = 99; }', '$res', '12'),
    ('int $s1 = 0; for ($x2 in {1,2,3}) $s1 += $x2;', '$s1', '6'),
    ('int $dw = 0; do { $dw++; } while ($dw < 5);', '$dw', '5'),
    ('int $k; for ($k = 0; $k < 3; $k++) {}', '$k', '3'),
    ('string $a1[] = {"a"}; appendStringArray($a1, {"b","c"}, 2);', 'size($a1)', '3'),
    ('string $t2[]; tokenize "a:b:c" ":" $t2;', '$t2[2]', 'c'), ('', 'substring("hello", 2, 4)', 'ell'),
    ('', 'match("[0-9]+", "abc123def")', '123'), ('', 'substitute("[0-9]+$", "pCube12", "")', 'pCube'),
    ('', 'gmatch("abc", "a?c")', '1'), ('', 'stringArrayToString(sort({"c","a","b"}), ",")', 'a,b,c'),
    ('', 'fmod(-7, 3)', '-1'), ('', 'floor(-2.5)', '-3'), ('', 'clamp(0, 1, 2.5)', '1'), ('', 'mag(<<3,4,0>>)', '5'),
    ('', '3 > 2 ? "y" : "n"', 'y'), ('', '(string)2', '2'), ('', '`size "hello"`', '5'),
    ('string $ss = "abc";', '`substring $ss 1 2`', 'ab'), ('', '123456789012.0', '1.23456789e+11'),
]


def test_language_matches_maya():
    _new()
    c = kit.Checks()
    for pre, expr, want in CASES:
        try:
            got = _probe(pre, expr)
        except RuntimeError as ex:
            got = "ERR " + str(ex)
        c(f"{pre} {expr}: {got!r} != {want!r}", got == want)
    c.done()


def test_errors_like_maya():
    _new()
    for src, msg in (('"b" > "a";', 'Illegal operation ">" on data of type string.'),
                     ('print $nope;', '"$nope" is an undeclared variable.'),
                     ('noSuchProc 1 2;', 'Cannot find procedure "noSuchProc".')):
        try:
            maya_mel.mel_eval(src)
        except RuntimeError as ex:
            assert msg in str(ex), (src, str(ex))
        else:
            raise AssertionError(src)
    assert maya_mel.mel_eval('catch(`error "boom"`)') == 1
    assert maya_mel.mel_eval('catchQuiet(`polyCube -nosuchflag 1`)') == 1


def test_commands_through_the_shim():
    _new()
    r = maya_mel.mel_eval('polyCube -w 2 -h 3 -n "box";')
    assert r == ["box", "polyCube1"], r
    assert maya_mel.mel_eval('getAttr box.sx') == 1.0
    maya_mel.mel_eval('move -r 1 2 3 box; setAttr "box.rx" 45;')
    assert [round(v, 4) for v in maya_mel.mel_eval('xform -q -ws -t box')] == [1, 2, 3]
    assert round(maya_mel.mel_eval('getAttr box.rx'), 4) == 45
    assert maya_mel.mel_eval('string $s[] = `ls -sl`; $s[0]') == "box"
    maya_mel.mel_eval('select -cl; string $sel[] = `ls -sl`;')
    assert maya_mel.mel_eval('size($sel)') == 0
    # proc with array argument and command-syntax call of the proc
    maya_mel.mel_eval('global proc string[] mk(int $n) { string $out[]; for ($i = 0; $i < $n; $i++) '
                      '{ $r = `polySphere -n ("ball" + $i)`; $out[size($out)] = $r[0]; } return $out; }')
    assert maya_mel.mel_eval('mk 2') == ["ball0", "ball1"]
    assert cmds.objExists("ball1")
    # multi-use flag with several values per use
    maya_mel.mel_eval('curve -d 1 -p 0 0 0 -p 1 0 0 -p 1 1 0 -n "crv";')
    assert cmds.objExists("crv")
    # eval / function syntax for a command
    assert maya_mel.mel_eval('eval("objExists box")') == 1
    assert maya_mel.mel_eval('objExists("nothere")') == 0


def test_python_maya_mel_import_and_session_variables():
    _new()
    r = runner.run("import maya.mel as mel\nmel.eval('int $q = 41; $q + 1;')\nmel.eval('$q')", remember=False)
    assert not r.error and "41" in r.text, r
    r = runner.run("from maya import mel\nmel.eval('size(\"abc\")')", remember=False)
    assert not r.error and "3" in r.text, r


def test_command_line_mel_mode_and_script_editor_tab():
    _new()
    wm = bpy.context.window_manager
    assert wm.allset_cmd_lang == 'PYTHON'
    assert bpy.ops.allset.command_line_language() == {'FINISHED'}
    assert wm.allset_cmd_lang == 'MEL'
    from importlib import import_module
    command_line = import_module(kit.MODULE + ".command_line")
    res = command_line.submit('polyCube -n "fromCmdLine";')
    assert not res.error and res.text == "// Result: fromCmdLine polyCube1 //", res
    wm.allset_cmd_lang = 'PYTHON'
    se = import_module(kit.MODULE + ".ui.script_editor")
    se.ensure_texts()
    tab = next(t for t in se.script_texts() if t.get(se.LANG_PROP) == "MEL")
    _echo, res = se.run_text(tab, 'print "hi\\n"; size("four")')
    assert not res.error and ("OUTPUT", "hi") in res.lines and res.text == "// Result: 4 //", res


def test_source_file_and_auto_source():
    _new()
    d = tempfile.mkdtemp()
    with open(os.path.join(d, "lucyHelper.mel"), "w") as fh:
        fh.write('global proc int lucyHelper(int $a) { return $a * 2; }\n')
    path = os.path.join(d, "run_me.mel")
    with open(path, "w") as fh:
        fh.write('global int $lucyRan = 0;\n$lucyRan = 7;\npolyCube -n "sourced";\n')
    assert bpy.ops.allset.mel_source_file(filepath=path) == {'FINISHED'}
    assert cmds.objExists("sourced")
    os.environ["MAYA_SCRIPT_PATH"] = d
    try:
        assert maya_mel.mel_eval("lucyHelper(21)") == 42          # auto-sourced from the script path
    finally:
        del os.environ["MAYA_SCRIPT_PATH"]
