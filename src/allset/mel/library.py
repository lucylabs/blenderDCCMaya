# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL built-in functions and the common procedures of Maya's script library, re-implemented from Autodesk's
documented behaviour (results checked against Maya 2027.3 in parity 3100+): strings, arrays, math, vectors,
``eval`` / ``evalDeferred`` / ``source`` / ``catch`` / ``exists`` / ``whatIs``, ``print`` / ``error`` / ``warning``,
files (``fopen`` / ``fprint`` / ``fgetline`` ...), ``python``.

Each takes the interpreter and the evaluated arguments; ``TABLE`` maps MEL names to them.
"""

import fnmatch
import math
import os
import random
import re

from .values import (Arr, Mat, MelError, Vec, array_type, convert, to_array, to_float, to_int, to_str, to_vec,
                     type_of)

TABLE = {}


def builtin(*names):
    def deco(fn):
        for n in names or (fn.__name__.lstrip("_"),):
            TABLE[n] = fn
        return fn
    return deco


def _arr(v, etype="string"):
    if isinstance(v, Arr):
        return v
    if isinstance(v, (list, tuple)) and not isinstance(v, Vec):
        return Arr(list(v), array_type(list(v)) if v else etype)
    if v is None:
        return Arr([], etype)
    return Arr([v], type_of(v))


def _need_array(v, name):
    if not isinstance(v, Arr):
        raise MelError(f"{name}: the argument must be a variable of array type.")
    return v


# --- output / errors ---------------------------------------------------------------------------------------------

def _print_text(v):
    if isinstance(v, Arr):
        return "".join(to_str(x) + "\n" for x in v)
    if isinstance(v, Mat):
        return "".join(" ".join(to_str(c) for c in r) + "\n" for r in v)
    return to_str(v)


@builtin("print")
def _print(it, *args):
    it.emit("".join(_print_text(a) for a in args))


@builtin("error")
def _error(it, *args):
    words = [a for a in args if to_str(a) not in ("-n", "-noContext", "-sl", "-showLineNumber")]
    msg = " ".join(to_str(a) for a in words if not (to_str(a) in ("true", "false")))
    raise MelError(msg)


@builtin("warning")
def _warning(it, *args):
    words = [to_str(a) for a in args if to_str(a) not in ("-n", "-noContext", "-sl", "-showLineNumber")]
    it.emit(f"// Warning: {' '.join(words)} //\n", kind="WARNING")


@builtin("trace")
def _trace(it, *args):
    words = [to_str(a) for a in args if not to_str(a).startswith("-")]
    it.emit(" ".join(words) + "\n")


# --- evaluation --------------------------------------------------------------------------------------------------

@builtin("eval")
def _mel_eval(it, *args):
    """``eval`` runs its text at the top level (no access to the caller's local variables), returning the value of
    the last statement."""
    text = " ".join(to_str(a) for a in args)
    frames = it.frames
    try:
        return it.run(text, top=False)
    finally:
        it.frames = frames


@builtin("evalDeferred")
def _eval_deferred(it, *args):
    words = [a for a in args if not (isinstance(a, str) and a in ("-lp", "-lowestPriority", "-low", "-lowPriority",
                                                                     "-en", "-evaluateNext"))]
    text = " ".join(to_str(a) for a in words)
    it.deferred.append(text)


@builtin("evalEcho")
def _eval_echo(it, *args):
    text = " ".join(to_str(a) for a in args)
    it.emit(text + "\n", kind="ECHO")
    return _mel_eval(it, text)


@builtin("source")
def _source(it, *args):
    if not args:
        raise MelError("source: a file name is needed.")
    name = to_str(args[0])
    path = it.find_script(name) or (it.find_script(name + ".mel") if not name.endswith(".mel") else None)
    if path is None:
        raise MelError(f'Cannot find file "{name}" for source statement.')
    it.source_file(path)


@builtin("exists")
def _exists(it, name):
    name = to_str(name)
    if name in it.procs or name in TABLE:
        return 1
    if it.commands is not None and it.commands.has(name):
        return 1
    return 1 if it.find_script(name + ".mel") else 0


@builtin("whatIs")
def _what_is(it, name):
    name = to_str(name)
    if name.startswith("$"):
        c = it.lookup(name) or it.globals.get(name)
        if c is None:
            return "Unknown"
        kind = c.type + ("[]" if c.array else "")
        scope = "global variable" if it.globals.get(name) is c else "variable"
        return f"{kind} {scope}"
    if name in it.procs:
        return "Mel procedure entered interactively."
    if name in TABLE or (it.commands is not None and it.commands.has(name)):
        return "Command"
    path = it.find_script(name + ".mel")
    if path:
        return f"Script found in: {path}"
    return "Unknown"


@builtin("python")
def _python(it, code):
    """Run Python through the kit's Command Line runner (Blender's Run Script) and return its value."""
    from ..command_line import runner
    code = to_str(code)
    try:
        import ast
        ast.parse(code)
    except SyntaxError as ex:
        raise MelError(f"SyntaxError: {ex.msg}") from None
    value, error, printed = runner.run_text(runner.prepare(code), persist=True)
    if printed:
        it.emit(printed)
    if error is not None:
        raise MelError(error)
    from .values import from_python
    return from_python(value)


@builtin("pause")
def _pause(it, *args):
    return None


@builtin("getenv")
def _getenv(it, name):
    return os.environ.get(to_str(name), "")


@builtin("putenv")
def _putenv(it, name, value):
    os.environ[to_str(name)] = to_str(value)


# --- casts as functions ------------------------------------------------------------------------------------------

@builtin("int")
def _int(it, v):
    return to_int(v)


@builtin("float")
def _float(it, v):
    return to_float(v)


@builtin("string")
def _string(it, v):
    return to_str(v)


@builtin("vector")
def _vector(it, v):
    return to_vec(v)


# --- strings -----------------------------------------------------------------------------------------------------

@builtin("size")
def _size(it, v):
    if isinstance(v, (Arr, list, Mat)) and not isinstance(v, Vec):
        return len(v)
    return len(to_str(v))


@builtin("sizeBytes")
def _size_bytes(it, v):
    return len(to_str(v).encode("utf-8"))


@builtin("clear")
def _clear(it, arr):
    if isinstance(arr, list):
        del arr[:]
    return 0


@builtin("substring")
def _substring(it, s, a, b):
    s = to_str(s)
    a, b = to_int(a), to_int(b)
    if a < 1:
        a = 1
    if b < a:
        return ""
    return s[a - 1:b]


@builtin("startString")
def _start_string(it, s, n):
    return to_str(s)[:max(0, to_int(n))]


@builtin("endString")
def _end_string(it, s, n):
    s, n = to_str(s), to_int(n)
    return s[len(s) - n:] if n > 0 else ""


@builtin("startsWith")
def _starts_with(it, s, p):
    return int(to_str(s).startswith(to_str(p)))


@builtin("endsWith")
def _ends_with(it, s, p):
    return int(to_str(s).endswith(to_str(p)))


@builtin("toupper")
def _upper(it, s):
    return to_str(s).upper()


@builtin("tolower")
def _lower(it, s):
    return to_str(s).lower()


@builtin("capitalizeString")
def _capitalize(it, s):
    s = to_str(s)
    return s[:1].upper() + s[1:]


@builtin("uncapitalizeString")
def _uncapitalize(it, s):
    s = to_str(s)
    return s[:1].lower() + s[1:]


@builtin("strip")
def _strip(it, s):
    return to_str(s).strip(" \t\n\r")


@builtin("strcmp")
def _strcmp(it, a, b):
    a, b = to_str(a), to_str(b)
    return (a > b) - (a < b)


@builtin("tokenize")
def _tokenize(it, s, *rest):
    """``tokenize(string, [separators,] $array)``: the number of tokens; ``$array`` is filled."""
    if not rest:
        raise MelError("tokenize: an array variable is needed.")
    arr = rest[-1]
    seps = to_str(rest[0]) if len(rest) > 1 else " "
    arr = _need_array(arr, "tokenize")
    s = to_str(s)
    if seps:
        toks = [t for t in re.split("[" + re.escape(seps) + "]", s) if t]
    else:
        toks = [s] if s else []
    del arr[:]
    arr.extend(convert(t, arr.etype) for t in toks)
    return len(toks)


@builtin("tokenizeList")
def _tokenize_list(it, s, arr):
    return _tokenize(it, s, arr)


@builtin("stringToStringArray")
def _string_to_array(it, s, seps):
    seps = to_str(seps)
    s = to_str(s)
    toks = [t for t in re.split("[" + re.escape(seps) + "]", s) if t] if seps else [s]
    return Arr(toks, "string")


@builtin("stringArrayToString")
def _array_to_string(it, arr, sep):
    return to_str(sep).join(to_str(x) for x in _arr(arr))


def _mel_regex(pattern):
    """Maya's regular expressions (``match`` / ``substitute``) are POSIX-like; Python's re understands the common
    subset ("." "*" "+" "?" "^" "$" "[...]" "(...)" "\\")."""
    try:
        return re.compile(to_str(pattern))
    except re.error as ex:
        raise MelError(f"Invalid regular expression: {ex}") from None


@builtin("match")
def _match(it, pattern, s):
    m = _mel_regex(pattern).search(to_str(s))
    return m.group() if m else ""


@builtin("substitute")
def _substitute(it, pattern, s, repl):
    s = to_str(s)
    m = _mel_regex(pattern).search(s)
    if not m:
        return s
    return s[:m.start()] + to_str(repl) + s[m.end():]


@builtin("substituteAllString")
def _substitute_all(it, s, old, new):
    old = to_str(old)
    return to_str(s).replace(old, to_str(new)) if old else to_str(s)


@builtin("gmatch")
def _gmatch(it, s, pattern):
    return int(fnmatch.fnmatchcase(to_str(s), to_str(pattern)))


@builtin("isValidString")
def _is_valid_string(it, s, pattern):
    m = _mel_regex(pattern).match(to_str(s))
    return int(bool(m) and m.end() == len(to_str(s)))


@builtin("isValidObjectName")
def _is_valid_object_name(it, s):
    return int(bool(re.match(r"^[A-Za-z_|:][\w|:]*$", to_str(s))))


@builtin("encodeString")
def _encode_string(it, s):
    s = to_str(s)
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t").replace("\r", "\\r")


@builtin("formValidObjectName")
def _form_valid_name(it, s):
    s = re.sub(r"[^\w]", "_", to_str(s))
    return s if not s[:1].isdigit() else "_" + s


@builtin("basename")
def _basename(it, path, suffix):
    b = to_str(path).rstrip("/").rsplit("/", 1)[-1]
    suffix = to_str(suffix)
    if suffix and b.endswith(suffix):
        b = b[:-len(suffix)]
    return b


@builtin("dirname")
def _dirname(it, path):
    p = to_str(path)
    return p.rsplit("/", 1)[0] if "/" in p else ""


@builtin("fromNativePath")
def _from_native(it, p):
    return to_str(p).replace("\\", "/") if os.sep == "\\" else to_str(p)


@builtin("toNativePath")
def _to_native(it, p):
    return to_str(p).replace("/", os.sep)


@builtin("plugNode")
def _plug_node(it, plug):
    return to_str(plug).split(".", 1)[0]


@builtin("plugAttr")
def _plug_attr(it, plug):
    s = to_str(plug)
    return s.split(".", 1)[1] if "." in s else ""


@builtin("shortNameOf")
def _short_name_of(it, name):
    n = to_str(name)
    if it.commands is not None and not it.commands.exists(n):
        return ""
    return n.rsplit("|", 1)[-1]


@builtin("longNameOf")
def _long_name_of(it, name):
    n = to_str(name)
    if it.commands is None or not it.commands.exists(n):
        return ""
    try:
        r = it.commands.python("ls", [n], {"long": True})
        return r[0] if r else ""
    except Exception:
        return ""


# --- string arrays (Maya's script library procedures) ------------------------------------------------------------

@builtin("stringArrayContains")
def _sa_contains(it, item, arr):
    return int(to_str(item) in [to_str(x) for x in _arr(arr)])


@builtin("stringArrayCount")
def _sa_count(it, item, arr):
    return [to_str(x) for x in _arr(arr)].count(to_str(item))


@builtin("stringArrayFind")
def _sa_find(it, item, start, arr):
    items = [to_str(x) for x in _arr(arr)]
    item = to_str(item)
    for i in range(max(0, to_int(start)), len(items)):
        if items[i] == item:
            return i
    return -1


@builtin("stringArrayRemove")
def _sa_remove(it, remove, arr):
    gone = {to_str(x) for x in _arr(remove)}
    return Arr([to_str(x) for x in _arr(arr) if to_str(x) not in gone], "string")


@builtin("stringArrayRemoveExact")
def _sa_remove_exact(it, remove, arr):
    out = [to_str(x) for x in _arr(arr)]
    for r in _arr(remove):
        if to_str(r) in out:
            out.remove(to_str(r))
    return Arr(out, "string")


@builtin("stringArrayRemoveDuplicates")
def _sa_remove_dups(it, arr):
    seen, out = set(), []
    for x in _arr(arr):
        s = to_str(x)
        if s not in seen:
            seen.add(s)
            out.append(s)
    return Arr(out, "string")


@builtin("stringArrayRemoveAtIndex")
def _sa_remove_at(it, index, arr):
    out = [to_str(x) for x in _arr(arr)]
    i = to_int(index)
    if 0 <= i < len(out):
        del out[i]
    return Arr(out, "string")


@builtin("stringArrayCatenate")
def _sa_catenate(it, a, b):
    return Arr([to_str(x) for x in _arr(a)] + [to_str(x) for x in _arr(b)], "string")


@builtin("stringArrayIntersector")
def _sa_intersect(it, a, b):
    bs = {to_str(x) for x in _arr(b)}
    return Arr([to_str(x) for x in _arr(a) if to_str(x) in bs], "string")


@builtin("stringArrayReverse")
def _sa_reverse(it, arr):
    return Arr([to_str(x) for x in reversed(_arr(arr))], "string")


@builtin("appendStringArray")
def _append_string_array(it, to, frm, count):
    to = _need_array(to, "appendStringArray")
    src = _arr(frm)
    to.extend(to_str(x) for x in list(src)[:to_int(count)])


@builtin("stringArrayInsertAtIndex")
def _sa_insert(it, index, arr, item):
    arr = _need_array(arr, "stringArrayInsertAtIndex")
    i = to_int(index)
    if i < 0:
        return 0
    arr.insert(min(i, len(arr)), to_str(item))
    return 1


@builtin("stringArrayAddPrefix")
def _sa_prefix(it, arr, prefix):
    return Arr([to_str(prefix) + to_str(x) for x in _arr(arr)], "string")


@builtin("stringArrayAddSuffix")
def _sa_suffix(it, arr, suffix):
    return Arr([to_str(x) + to_str(suffix) for x in _arr(arr)], "string")


@builtin("intArrayContains")
def _ia_contains(it, item, arr):
    return int(to_int(item) in [to_int(x) for x in _arr(arr, "int")])


@builtin("intArrayCount")
def _ia_count(it, item, arr):
    return [to_int(x) for x in _arr(arr, "int")].count(to_int(item))


@builtin("intArrayFind")
def _ia_find(it, item, start, arr):
    items = [to_int(x) for x in _arr(arr, "int")]
    for i in range(max(0, to_int(start)), len(items)):
        if items[i] == to_int(item):
            return i
    return -1


@builtin("intArrayRemoveDuplicates")
def _ia_remove_dups(it, arr):
    seen, out = set(), []
    for x in _arr(arr, "int"):
        if to_int(x) not in seen:
            seen.add(to_int(x))
            out.append(to_int(x))
    return Arr(out, "int")


@builtin("intArrayToString")
def _ia_to_string(it, arr, sep):
    return to_str(sep).join(to_str(to_int(x)) for x in _arr(arr, "int"))


@builtin("floatArrayContains")
def _fa_contains(it, item, arr):
    if isinstance(arr, Arr) and arr.etype == "int":
        raise MelError("Cannot convert data of type int[] to type float[].")
    return int(to_float(item) in [to_float(x) for x in _arr(arr, "float")])


@builtin("floatArrayToString")
def _fa_to_string(it, arr, sep):
    return to_str(sep).join(to_str(to_float(x)) for x in _arr(arr, "float"))


@builtin("sort")
def _sort(it, arr):
    a = _arr(arr)
    if a.etype == "string":
        return Arr(sorted(to_str(x) for x in a), "string")
    if a.etype == "int":
        return Arr(sorted(to_int(x) for x in a), "int")
    return Arr(sorted(to_float(x) for x in a), "float")


# --- math --------------------------------------------------------------------------------------------------------

def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else to_float(v)


@builtin("abs")
def _abs(it, v):
    if isinstance(v, Vec):
        return Vec(*(abs(c) for c in v))
    return float(abs(_num(v)))


@builtin("sign")
def _sign(it, v):
    f = to_float(v)
    return float((f > 0) - (f < 0))


@builtin("floor")
def _floor(it, v):
    return float(math.floor(to_float(v)))


@builtin("ceil")
def _ceil(it, v):
    return float(math.ceil(to_float(v)))


@builtin("trunc")
def _trunc(it, v):
    return float(math.trunc(to_float(v)))


@builtin("sqrt")
def _sqrt(it, v):
    f = to_float(v)
    return math.sqrt(f) if f >= 0 else math.nan


@builtin("pow")
def _pow(it, a, b):
    try:
        return math.pow(to_float(a), to_float(b))
    except (ValueError, OverflowError):
        return math.nan


@builtin("exp")
def _exp(it, v):
    return math.exp(to_float(v))


@builtin("log")
def _log(it, v):
    f = to_float(v)
    return math.log(f) if f > 0 else (-math.inf if f == 0 else math.nan)


@builtin("log10")
def _log10(it, v):
    f = to_float(v)
    return math.log10(f) if f > 0 else (-math.inf if f == 0 else math.nan)


def _trig(fn):
    def f(it, v):
        try:
            return fn(to_float(v))
        except ValueError:
            return math.nan
    return f


for _n, _f in (("sin", math.sin), ("cos", math.cos), ("tan", math.tan), ("asin", math.asin), ("acos", math.acos),
               ("atan", math.atan), ("sinh", math.sinh), ("cosh", math.cosh), ("tanh", math.tanh)):
    TABLE[_n] = _trig(_f)


@builtin("sind")
def _sind(it, v):
    return math.sin(math.radians(to_float(v)))


@builtin("cosd")
def _cosd(it, v):
    return math.cos(math.radians(to_float(v)))


@builtin("tand")
def _tand(it, v):
    return math.tan(math.radians(to_float(v)))


@builtin("asind")
def _asind(it, v):
    return math.degrees(math.asin(to_float(v)))


@builtin("acosd")
def _acosd(it, v):
    return math.degrees(math.acos(to_float(v)))


@builtin("atand")
def _atand(it, v):
    return math.degrees(math.atan(to_float(v)))


@builtin("atan2")
def _atan2(it, a, b):
    return math.atan2(to_float(a), to_float(b))


@builtin("atan2d")
def _atan2d(it, a, b):
    return math.degrees(math.atan2(to_float(a), to_float(b)))


@builtin("hypot")
def _hypot(it, a, b):
    return math.hypot(to_float(a), to_float(b))


@builtin("fmod")
def _fmod(it, a, b):
    b = to_float(b)
    return math.fmod(to_float(a), b) if b else math.nan


@builtin("min")
def _min(it, a, b):
    if isinstance(a, int) and isinstance(b, int) and not isinstance(a, bool):
        return float(min(a, b))
    return float(min(to_float(a), to_float(b)))


@builtin("max")
def _max(it, a, b):
    return float(max(to_float(a), to_float(b)))


@builtin("clamp")
def _clamp(it, lo, hi, v):
    return float(min(max(to_float(v), to_float(lo)), to_float(hi)))


@builtin("deg_to_rad")
def _deg_to_rad(it, v):
    import struct
    r = to_float(v) * math.pi / 180.0
    return struct.unpack("f", struct.pack("f", r))[0]       # Maya computes these two in single precision


@builtin("rad_to_deg")
def _rad_to_deg(it, v):
    import struct
    r = to_float(v) * 180.0 / math.pi
    return struct.unpack("f", struct.pack("f", r))[0]


@builtin("linstep")
def _linstep(it, a, b, v):
    a, b, v = to_float(a), to_float(b), to_float(v)
    if b == a:
        return 0.0 if v < a else 1.0
    return min(1.0, max(0.0, (v - a) / (b - a)))


@builtin("smoothstep")
def _smoothstep(it, a, b, v):
    t = _linstep(it, a, b, v)
    return t * t * (3 - 2 * t)


@builtin("equivalent")
def _equivalent(it, a, b):
    return int(abs(to_float(a) - to_float(b)) <= 1e-5)


@builtin("equivalentTol")
def _equivalent_tol(it, a, b, tol):
    return int(abs(to_float(a) - to_float(b)) <= to_float(tol))


@builtin("floatEq")
def _float_eq(it, a, b):
    return int(abs(to_float(a) - to_float(b)) <= 1e-5)


_RNG = random.Random()


@builtin("rand")
def _rand(it, a, b=None):
    if isinstance(a, Vec):
        lo, hi = (Vec(), a) if b is None else (a, to_vec(b))
        return Vec(*(_RNG.uniform(lo[i], hi[i]) for i in range(3)))
    lo, hi = (0.0, to_float(a)) if b is None else (to_float(a), to_float(b))
    return _RNG.uniform(lo, hi)


@builtin("seed")
def _seed(it, v):
    _RNG.seed(to_int(v))
    return to_int(v)


@builtin("gauss")
def _gauss(it, v):
    return _RNG.gauss(0, to_float(v))


@builtin("sphrand")
def _sphrand(it, r):
    r = to_float(r)
    while True:
        v = [_RNG.uniform(-r, r) for _ in range(3)]
        if sum(c * c for c in v) <= r * r:
            return Vec(*v)


# --- vectors -----------------------------------------------------------------------------------------------------

@builtin("mag")
def _mag(it, v):
    v = to_vec(v)
    return math.sqrt(v[0] ** 2 + v[1] ** 2 + v[2] ** 2)


@builtin("mag2")
def _mag2(it, v):
    v = to_vec(v)
    return v[0] ** 2 + v[1] ** 2 + v[2] ** 2


@builtin("unit")
def _unit(it, v):
    v = to_vec(v)
    m = _mag(it, v)
    return Vec(*(c / m for c in v)) if m else Vec()


@builtin("dot")
def _dot(it, a, b):
    a, b = to_vec(a), to_vec(b)
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


@builtin("cross")
def _cross(it, a, b):
    a, b = to_vec(a), to_vec(b)
    return Vec(a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


@builtin("angle")
def _angle(it, a, b):
    ma, mb = _mag(it, a), _mag(it, b)
    if not ma or not mb:
        return 0.0
    c = _dot(it, a, b) / (ma * mb)
    return math.acos(max(-1.0, min(1.0, c)))


@builtin("rot")
def _rot(it, v, axis, ang):
    """``rot(vector, axis, radians)``: ``v`` rotated about ``axis`` (right hand)."""
    v, k = to_vec(v), _unit(it, axis)
    a = to_float(ang)
    c, s = math.cos(a), math.sin(a)
    d = _dot(it, k, v)
    kx = _cross(it, k, v)
    return Vec(*(v[i] * c + kx[i] * s + k[i] * d * (1 - c) for i in range(3)))


@builtin("hsv_to_rgb")
def _hsv_to_rgb(it, v):
    import colorsys
    h, s, val = to_vec(v)
    return Vec(*colorsys.hsv_to_rgb(h, s, val))


@builtin("rgb_to_hsv")
def _rgb_to_hsv(it, v):
    import colorsys
    return Vec(*colorsys.rgb_to_hsv(*to_vec(v)))


# --- files -------------------------------------------------------------------------------------------------------

_FILES = {}


@builtin("fopen")
def _fopen(it, path, mode="w"):
    mode = to_str(mode) or "w"
    try:
        fh = open(to_str(path), mode.replace("b", "") + ("" if "b" in mode else ""), encoding="utf-8", newline="")
    except OSError:
        return 0
    fid = max(_FILES, default=0) + 1
    _FILES[fid] = fh
    return fid


def _file(fid):
    fh = _FILES.get(to_int(fid))
    if fh is None:
        raise MelError("Invalid file identifier.")
    return fh


@builtin("fclose")
def _fclose(it, fid):
    fh = _FILES.pop(to_int(fid), None)
    if fh is not None:
        fh.close()


@builtin("fprint")
def _fprint(it, fid, text):
    _file(fid).write(to_str(text))


@builtin("fwrite")
def _fwrite(it, fid, value):
    _file(fid).write(to_str(value))


@builtin("fflush")
def _fflush(it, fid):
    _file(fid).flush()


@builtin("fgetline")
def _fgetline(it, fid):
    return _file(fid).readline()


@builtin("fgetword")
def _fgetword(it, fid, *seps):
    fh = _file(fid)
    sep = to_str(seps[0]) if seps else " \v\t\n\r"
    out = []
    while True:
        c = fh.read(1)
        if not c:
            break
        if c in sep:
            if out:
                break
            continue
        out.append(c)
    return "".join(out)


@builtin("fread")
def _fread(it, fid, kind=""):
    return _file(fid).read()


@builtin("feof")
def _feof(it, fid):
    fh = _file(fid)
    pos = fh.tell()
    c = fh.read(1)
    if not c:
        return 1
    fh.seek(pos)
    return 0


@builtin("frewind")
def _frewind(it, fid):
    _file(fid).seek(0)


@builtin("filetest")
def _filetest(it, *args):
    flag = to_str(args[0]) if len(args) > 1 else "-e"
    path = to_str(args[-1])
    if flag in ("-d",):
        return int(os.path.isdir(path))
    if flag in ("-f",):
        return int(os.path.isfile(path))
    if flag in ("-r",):
        return int(os.access(path, os.R_OK))
    if flag in ("-w",):
        return int(os.access(path, os.W_OK))
    if flag in ("-s",):
        return int(os.path.isfile(path) and os.path.getsize(path) > 0)
    return int(os.path.exists(path))


@builtin("getFileList")
def _get_file_list(it, *args):
    folder, spec = "", "*"
    i = 0
    while i < len(args):
        a = to_str(args[i])
        if a in ("-folder", "-fld"):
            folder = to_str(args[i + 1])
            i += 2
        elif a in ("-filespec", "-fs"):
            spec = to_str(args[i + 1])
            i += 2
        else:
            i += 1
    try:
        names = sorted(os.listdir(folder or "."))
    except OSError:
        return Arr([], "string")
    return Arr([n for n in names if fnmatch.fnmatch(n, spec)], "string")


@builtin("sysFile")
def _sys_file(it, *args):
    flag = to_str(args[0]) if args else ""
    if flag in ("-makeDir", "-md"):
        os.makedirs(to_str(args[1]), exist_ok=True)
        return 1
    if flag in ("-delete", "-del"):
        try:
            os.remove(to_str(args[1]))
            return 1
        except OSError:
            return 0
    raise MelError(f"sysFile: flag {flag} is not supported")


# --- misc --------------------------------------------------------------------------------------------------------

@builtin("timerX")
def _timer_x(it, *args):
    import time
    if args and to_str(args[0]) in ("-st", "-startTime"):
        return time.perf_counter() - to_float(args[1])
    return time.perf_counter()


@builtin("waitCursor")
def _wait_cursor(it, *args):
    return 0


@builtin("refresh")
def _refresh(it, *args):
    return None


@builtin("flushUndo")
def _flush_undo(it, *args):
    return None


@builtin("scriptEditorInfo")
def _script_editor_info(it, *args):
    return None


@builtin("matrix")
def _matrix(it, *args):
    return Mat([[to_float(x) for x in args]])


_ = to_array    # re-exported for builtin modules of hosts
