# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL values and conversions (Maya's documented rules, checked against Maya 2027.3 in parity 3100+).

int / float / string are Python int / float / str, a vector is ``Vec`` (3 floats), a matrix ``Mat`` (rows of
floats), an array ``Arr`` (a list with its element type). Floats print with 10 significant digits
(``1.0/3`` -> "0.3333333333", ``1e-05``); int conversion truncates; a string converts to its leading number
("12abc" -> 12, "abc" -> 0); a vector converts to a number as its length.
"""

import math
import re


class MelError(Exception):
    """A MEL run-time error (Maya's ``// Error: ...``)."""

    def __init__(self, message, line=None):
        Exception.__init__(self, message)
        self.message = message
        self.line = line


class Vec(tuple):
    __slots__ = ()

    def __new__(cls, x=0.0, y=0.0, z=0.0):
        return tuple.__new__(cls, (float(x), float(y), float(z)))


class Mat(list):
    """Matrix rows (lists of floats)."""

    @classmethod
    def zeros(cls, rows, cols):
        return cls([0.0] * cols for _ in range(rows))


class Arr(list):
    """A MEL array: ``etype`` is "int", "float", "string" or "vector"."""
    __slots__ = ("etype",)

    def __init__(self, items=(), etype="string"):
        list.__init__(self, items)
        self.etype = etype


DEFAULTS = {"int": 0, "float": 0.0, "string": "", "vector": Vec()}
_LEAD_FLOAT = re.compile(r"^\s*[+-]?(?:\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)")
_LEAD_INT = re.compile(r"^\s*[+-]?\d+")


def default(typ):
    return DEFAULTS[typ]


def fmt_float(v):
    if v != v:
        return "nan"
    if v in (math.inf, -math.inf):
        return "inf" if v > 0 else "-inf"
    s = "%.10g" % v
    return s


def type_of(v):
    """MEL type name of a value: int, float, string, vector, matrix, or <type>[] for arrays."""
    if isinstance(v, bool) or isinstance(v, int):
        return "int"
    if isinstance(v, float):
        return "float"
    if isinstance(v, str):
        return "string"
    if isinstance(v, Vec):
        return "vector"
    if isinstance(v, Mat):
        return "matrix"
    if isinstance(v, Arr):
        return v.etype + "[]"
    if isinstance(v, (list, tuple)):
        return "string[]"
    return "string"


def to_str(v):
    if isinstance(v, str):
        return v
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return fmt_float(v)
    if isinstance(v, Vec):
        return " ".join(fmt_float(c) for c in v)
    if isinstance(v, Mat):
        return " ".join(fmt_float(c) for row in v for c in row)
    if isinstance(v, (Arr, list, tuple)):
        if len(v) == 1:
            return to_str(v[0])
        raise MelError(f"Cannot cast data of type {type_of(v)} to string.")
    if v is None:
        return ""
    return str(v)


def to_float(v):
    if isinstance(v, float):
        return v
    if isinstance(v, (int, bool)):
        return float(v)
    if isinstance(v, str):
        m = _LEAD_FLOAT.match(v)
        return float(m.group()) if m else 0.0
    if isinstance(v, Vec):
        return math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
    if isinstance(v, (Arr, list, tuple)):
        if len(v) == 1:
            return to_float(v[0])
        raise MelError(f"Cannot cast data of type {type_of(v)} to float.")
    if v is None:
        return 0.0
    return float(v)


def to_int(v):
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, int):
        return v
    if isinstance(v, float):
        if v != v or v in (math.inf, -math.inf):
            return 0
        return int(v)               # toward zero
    if isinstance(v, str):
        m = _LEAD_FLOAT.match(v)
        return int(float(m.group())) if m else 0
    if isinstance(v, Vec):
        return int(to_float(v))
    if isinstance(v, (Arr, list, tuple)):
        if len(v) == 1:
            return to_int(v[0])
        raise MelError(f"Cannot cast data of type {type_of(v)} to int.")
    if v is None:
        return 0
    return int(v)


def to_vec(v):
    if isinstance(v, Vec):
        return v
    if isinstance(v, (int, float, bool)):
        f = float(v)
        return Vec(f, f, f)
    if isinstance(v, str):
        parts = v.split()
        vals = [to_float(p) for p in parts[:3]] + [0.0] * (3 - min(3, len(parts)))
        return Vec(*vals)
    if isinstance(v, (Arr, list, tuple)):
        vals = [to_float(x) for x in list(v)[:3]] + [0.0] * (3 - min(3, len(v)))
        return Vec(*vals)
    if v is None:
        return Vec()
    raise MelError(f"Cannot convert data of type {type_of(v)} to type vector.")


def convert(v, typ):
    """``v`` as a scalar of MEL type ``typ``."""
    if typ == "int":
        return to_int(v)
    if typ == "float":
        return to_float(v)
    if typ == "string":
        return to_str(v)
    if typ == "vector":
        return to_vec(v)
    if typ == "matrix":
        if isinstance(v, Mat):
            return v
        raise MelError(f"Cannot convert data of type {type_of(v)} to type matrix.")
    raise MelError(f"Unknown type {typ}")


def to_array(v, etype):
    """``v`` as a new ``Arr`` of ``etype`` (an array is copied; a scalar becomes a one-element array)."""
    if v is None:
        return Arr([], etype)
    if isinstance(v, (Arr, list, tuple)) and not isinstance(v, Vec):
        return Arr([convert(x, etype) for x in v], etype)
    return Arr([convert(v, etype)], etype)


def truth(v):
    if isinstance(v, str):
        return to_int(v) != 0
    if isinstance(v, Vec):
        return any(v)
    if isinstance(v, (Arr, list)):
        raise MelError(f"Cannot cast data of type {type_of(v)} to int.")
    return bool(v)


def array_type(items):
    """Element type of an array literal: string if any string, else vector, float, int."""
    kinds = {type_of(x) for x in items}
    if "string" in kinds:
        return "string"
    if "vector" in kinds:
        return "vector"
    if "float" in kinds:
        return "float"
    return "int"


def kit_float(f):
    """A float read from the kit's scene (Blender stores single precision): rounded to 7 significant digits and
    float noise near zero dropped, so MEL's 10-digit printing shows Maya's numbers (5, not 4.999999888)."""
    if f != f or f in (math.inf, -math.inf):
        return f
    if abs(f) < 5e-7:
        return 0.0
    return float("%.7g" % f)


def from_python(v):
    """A Python command result as a MEL value: lists flatten into int[] / float[] / string[], bool -> int, tuples
    of 3 floats from a vector-valued getAttr stay float[]; floats through ``kit_float``."""
    if v is None:
        return None
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, float):
        return kit_float(v)
    if isinstance(v, (int, str, Vec, Arr, Mat)):
        return v
    if isinstance(v, dict):
        return Arr([to_str(x) for kv in v.items() for x in kv], "string")
    try:
        items = list(_flat(v))
    except TypeError:
        return to_str(v)
    if any(isinstance(x, str) for x in items):
        return Arr([to_str(x) for x in items], "string")
    if any(isinstance(x, float) for x in items):
        return Arr([kit_float(float(x)) for x in items], "float")
    if not items:
        return Arr([], "string")
    return Arr([int(x) for x in items], "int")


def _flat(v):
    for x in v:
        if isinstance(x, (list, tuple)) and not isinstance(x, str):
            yield from _flat(x)
        elif isinstance(x, bool):
            yield int(x)
        else:
            yield x


def to_python(v):
    """A MEL value as maya.mel.eval returns it: int, float, str, list, tuple of 3 floats (vector)."""
    if isinstance(v, Vec):
        return tuple(v)
    if isinstance(v, Mat):
        return [list(r) for r in v]
    if isinstance(v, Arr):
        return [to_python(x) for x in v]
    return v
