# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL command syntax -> the kit's ``maya.cmds`` look-alike (``command_line/cmds_shim.py``).

``polyCube -w 2 -sx 3 -n "box";`` runs ``cmds.polyCube(w=2, sx=3, n="box")``. Flags are read with Maya 2027's
command syntax (``syntax.json``, from Maya's public ``help`` output, tools/gen_mel_syntax.py): how many arguments
each flag takes and of which type, multi-use flags (``curve -p 0 0 0 -p 1 0 0`` -> ``p=[(0, 0, 0), (1, 0, 0)]``),
flags that take no argument in query mode (``polyCube -q -w`` -> ``q=True, w=True``) unless Maya marks them
"query argument" (``keyframe -q -t 10 -vc``). A flag without arguments is ``True``; ``on`` / ``off`` / ``yes`` /
``no`` / ``true`` / ``false`` are booleans; ``"1:10"`` ranges are (start, end) tuples. Positional words that read as
numbers are numbers. The Python result comes back as a MEL value (``values.from_python``).
"""

import json
import keyword
import os
import re

from .interp import Flag, Word, word_value
from .values import Arr, MelError, Vec, from_python, to_float, to_int, to_str

_SYNTAX = {}
# commands whose MEL result is an array where maya.cmds gives one value (polyEvaluate -v: MEL int[], Python int)
ARRAY_RESULT = {"polyEvaluate"}
_BOOL_WORDS = {"on": True, "yes": True, "true": True, "off": False, "no": False, "false": False}


def syntax(name):
    """{flag (short and long): (long, short, codes, multi, qarg)} of a Maya command, None if unknown."""
    if not _SYNTAX:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "syntax.json")
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
        _SYNTAX["_raw"] = raw
    raw = _SYNTAX["_raw"]
    if name in _SYNTAX:
        return _SYNTAX[name]
    rec = raw.get(name)
    if rec is None:
        _SYNTAX[name] = None
        return None
    table = {}
    for f in rec[1]:
        short, long, codes, multi, qarg = f.split(" ")
        spec = (long, short, "" if codes == "-" else codes, multi == "1", int(qarg))
        table[short] = spec
        table[long] = spec
    _SYNTAX[name] = table
    return table


def _bool(v):
    if isinstance(v, str):
        low = v.lower()
        if low in _BOOL_WORDS:
            return _BOOL_WORDS[low]
        return bool(to_int(v))
    return bool(to_int(v)) if not isinstance(v, bool) else v


_RANGE = re.compile(r"^\s*([-+]?[\d.eE+-]*)\s*:\s*([-+]?[\d.eE+-]*)\s*$")


def _range(v, integer=False):
    conv = to_int if integer else to_float
    if isinstance(v, str):
        m = _RANGE.match(v)
        if m:
            a, b = m.group(1), m.group(2)
            return (conv(a) if a else None, conv(b) if b else None) if (a or b) else ()
        return conv(word_value(v))
    if isinstance(v, (Arr, list, tuple)) and not isinstance(v, Vec):
        return tuple(conv(x) for x in v)
    return conv(v)


def _arg(code, v):
    """A flag argument of type ``code`` as Python passes it to maya.cmds."""
    if code == "S":
        if isinstance(v, Arr):
            return [to_str(x) for x in v]
        return str(v) if type(v) in (Word, Flag) else to_str(v)
    if code == "I":
        if isinstance(v, Arr):
            return [to_int(x) for x in v]
        return to_int(word_value(v) if type(v) is Word else v)
    if code == "F":
        if isinstance(v, Arr):
            return [to_float(x) for x in v]
        return to_float(word_value(v) if type(v) is Word else v)
    if code == "B":
        return _bool(str(v) if type(v) is Word else v)
    if code == "R":
        return _range(str(v) if type(v) is Word else v)
    if code == "X":
        return _range(str(v) if type(v) is Word else v, integer=True)
    if code == "A":
        if isinstance(v, (Arr, list)):
            return [to_str(x) for x in v]
        return [to_str(v)]
    return _plain(v)


def _plain(v):
    if type(v) is Word:
        return word_value(v)
    if type(v) is Flag:
        return str(v)
    if isinstance(v, Vec):
        return tuple(v)
    if isinstance(v, Arr):
        return list(v)
    return v


def _kw_name(flag, spec):
    name = flag[1:]
    if keyword.iskeyword(name) or name in ("print", "exec"):
        return spec[0] if spec else name
    return name


def parse_flags(name, items, table):
    """(positional args, keyword args) of a command-syntax call."""
    query = False
    for it in items:
        if type(it) is Flag and it[1:] in ("q", "query"):
            query = True
    pos, kw = [], {}
    multis, multis_key = {}, {}
    i, n = 0, len(items)
    while i < n:
        it = items[i]
        if type(it) is not Flag:
            if isinstance(it, Arr):
                pos.extend(_plain(x) for x in it)
            elif isinstance(it, Vec):
                pos.extend(it)
            else:
                pos.append(_plain(it))
            i += 1
            continue
        i += 1
        fname = it[1:]
        spec = table.get(fname) if table is not None else None
        if table is not None and spec is None:
            raise MelError(f"Invalid flag '{it}'")
        if spec is None:
            # a command without Maya syntax (a kit command): one value when one follows
            if i < n and type(items[i]) is not Flag:
                kw[fname] = _plain(items[i])
                i += 1
            else:
                kw[fname] = True
            continue
        long, short, codes, multi, qarg = spec
        if query and fname not in ("q", "query", "e", "edit") and not qarg:
            codes = ""
        if query and qarg == 2 and (i >= n or type(items[i]) is Flag):
            codes = ""
        if not codes:
            value = True
        else:
            vals = []
            # a single array / vector argument may hold every value of a multi-argument flag
            if len(codes) > 1 and i < n and isinstance(items[i], (Arr, Vec)) and len(items[i]) == len(codes):
                vals = [_arg(c, x) for c, x in zip(codes, items[i])]
                i += 1
            else:
                for c in codes:
                    if i >= n:
                        raise MelError(f"Flag '{it}' must be passed a {len(codes)} argument(s).")
                    if type(items[i]) is Flag:
                        raise MelError(f"Flag '{it}' must be passed a value.")
                    vals.append(_arg(c, items[i]))
                    i += 1
            value = vals[0] if len(vals) == 1 else tuple(vals)
        key = _kw_name(it, spec)
        if multi:
            key = multis_key.setdefault(long, key)
            multis.setdefault(key, (len(codes) > 1, []))[1].append(value)
        else:
            kw[key] = value
    for key, (tupled, vals) in multis.items():
        kw[key] = vals if (tupled or len(vals) > 1) else vals[0]
    return pos, kw



def _function_items(args):
    """Function-syntax arguments of a command (``getAttr("pCube1.tx")``, ``ls("-sl")``) as command items."""
    out = []
    for a in args:
        if isinstance(a, str) and type(a) is not Flag and re.match(r"^-[A-Za-z_]\w*$", a):
            out.append(Flag(a))
        else:
            out.append(a)
    return out


class ShimCommands:
    """The commands MEL can run: the kit's ``maya.cmds`` look-alike, by name."""

    passthrough = ()            # exception types a command may raise that are not MEL errors (a host's own)

    def __init__(self, shim=None, extra=None):
        self._shim = shim
        self.extra = dict(extra or {})          # name -> fn(*args, **kwargs): host commands (parity stand-ins)

    @property
    def shim(self):
        if self._shim is None:
            from ..command_line import cmds_shim
            self._shim = cmds_shim
        return self._shim

    def names(self):
        return set(getattr(self.shim, "__all__", ())) | set(self.extra)

    def has(self, name):
        if name in self.extra:
            return True
        names = getattr(self.shim, "__all__", None)
        if names is None:                    # a host's maya.cmds stand-in module (parity harness)
            return hasattr(self.shim, name)
        return name in names and hasattr(self.shim, name)

    def function(self, name):
        if name in self.extra:
            return self.extra[name]
        return getattr(self.shim, name)

    def exists(self, node):
        try:
            return bool(self.function("objExists")(node))
        except Exception:
            return False

    def python(self, name, args, kwargs):
        return self.function(name)(*args, **kwargs)

    def call(self, interp, name, items, func):
        if func:
            items = _function_items(items)
        table = syntax(name)
        pos, kw = parse_flags(name, items, table)
        fn = self.function(name)
        try:
            result = fn(*pos, **kw)
        except MelError:
            raise
        except self.passthrough:
            raise
        except Exception as ex:          # the command's own error (Maya: "// Error: line 1: <message>")
            msg = str(ex).strip() or type(ex).__name__
            if msg.startswith(("# Error: ", "// Error: ")):
                msg = msg.split(": ", 1)[1]
            err = MelError(msg)
            err.python = ex
            raise err from ex
        if name in ARRAY_RESULT and isinstance(result, (int, float)) and not isinstance(result, bool):
            result = [result]
        return from_python(result)
