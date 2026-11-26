# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya ASCII (.ma) reading: the file's MEL statements into a node graph.

A .ma file is a MEL command file of a fixed form (Autodesk's file format documentation): ``requires``,
``currentUnit``, ``fileInfo``, ``createNode <type> -n <name> -p <parent>``, ``setAttr`` (values, ``-type`` data:
double3, matrix, string, stringArray, componentList, polyFaces, nurbsCurve, Int32Array ...; ``-s`` sizes, ranges
``".vt[0:7]"``), ``addAttr``, ``connectAttr``, ``relationship``, ``select -ne :defaultNode``, ``parent``,
``lockNode``, ``file -r`` (references) and ``rename -uid``. Nothing is executed: statements are tokenised (a fast
reader for big meshes) and kept as nodes with their attribute statements and the connections. ``ma_build`` makes the
scene from the graph.
"""

import re

_TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|//[^\n]*|;|[^\s;"]+')
_ESC = {"n": "\n", "t": "\t", "r": "\r", "\\": "\\", '"': '"'}


def _unquote(t):
    body = t[1:-1]
    if "\\" not in body:
        return body
    return re.sub(r"\\(.)", lambda m: _ESC.get(m.group(1), m.group(1)), body)


class Str(str):
    """A quoted token (a string even when it looks like a number or a flag)."""
    __slots__ = ()


def statements(text):
    """MEL statements of a .ma text: lists of tokens (quoted ones as ``Str``)."""
    out, cur = [], []
    for m in _TOKEN.finditer(text):
        t = m.group()
        c = t[0]
        if c == ";":
            if cur:
                out.append(cur)
                cur = []
        elif c == '"':
            cur.append(Str(_unquote(t)))
        elif c == "/" and t.startswith("//"):
            continue
        else:
            cur.append(t)
    if cur:
        out.append(cur)
    return out


class SetAttr:
    __slots__ = ("attr", "type", "values", "flags")

    def __init__(self, attr, typ, values, flags):
        self.attr, self.type, self.values, self.flags = attr, typ, values, flags

    def __repr__(self):
        return f"SetAttr({self.attr!r}, {self.type!r}, {self.values[:6]!r}{'...' if len(self.values) > 6 else ''})"


class Node:
    __slots__ = ("type", "name", "parent", "attrs", "added", "shared", "order", "lines")

    def __init__(self, typ, name, parent=None, shared=False, order=0):
        self.type, self.name, self.parent, self.shared, self.order = typ, name, parent, shared, order
        self.attrs = []          # SetAttr in file order
        self.added = []          # addAttr flag dicts
        self.lines = []

    def __repr__(self):
        return f"Node({self.type}, {self.name!r}, parent={self.parent!r})"

    def get(self, *names):
        """The last setAttr of one of ``names`` (short or long attribute names), else None."""
        for sa in reversed(self.attrs):
            if sa.attr in names:
                return sa
        return None

    def value(self, *names, default=None):
        """A plain attribute value: one number / bool / string, or a list for compound values."""
        sa = self.get(*names)
        if sa is None:
            return default
        vals = sa.values
        if sa.type in ("string",):
            return vals[0] if vals else ""
        nums = [num(v) for v in vals]
        if len(nums) == 1:
            return nums[0]
        return nums

    def chunks(self, name):
        """setAttr statements of ``name`` or ``name[...]`` in file order (``.fc[0:5]`` polyFaces data)."""
        pre = name + "["
        return [sa for sa in self.attrs if sa.attr == name or (sa.attr.startswith(pre) and "]." not in sa.attr)]

    def multi(self, name):
        """Values of a multi attribute ``name[i]`` / ``name[a:b]`` as {index: [values]} (sizes from the ranges)."""
        out = {}
        pat = re.compile(r"^" + re.escape(name) + r"\[(\d+)(?::(\d+))?\]$")
        for sa in self.attrs:
            m = pat.match(sa.attr)
            if not m:
                continue
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            n = b - a + 1
            vals = sa.values
            per = len(vals) // n if n else 0
            for k in range(n):
                out[a + k] = vals[k * per:(k + 1) * per] if per else []
        return out


_BOOL = {"yes": 1.0, "no": 0.0, "on": 1.0, "off": 0.0, "true": 1.0, "false": 0.0}


def num(v):
    if isinstance(v, (int, float)):
        return v
    if isinstance(v, Str):
        return str(v)
    low = v.lower()
    if low in _BOOL:
        return _BOOL[low]
    try:
        return float(v) if any(c in v for c in ".eEn") else int(v)
    except ValueError:
        try:
            return float(v)
        except ValueError:
            return str(v)


class Scene:
    """The graph of a .ma file."""

    def __init__(self):
        self.nodes = {}            # name -> Node (the last created with that name; DAG paths in .paths)
        self.order = []            # nodes in file order
        self.paths = {}            # "|a|b" -> Node
        self.connections = []      # (src plug, dst plug, flags)
        self.relationships = []
        self.requires = []
        self.file_info = {}
        self.units = {}
        self.defaults = {}         # ":time1" etc. -> Node holding the setAttrs on Maya's default nodes
        self.references = []       # file -r statements
        self.parents = []          # parent -s -nc -r -add statements (instances)
        self.version = ""
        self.warnings = []

    def node(self, name):
        """A node by name or DAG path (``|grp|pCube1``, ``pCube1``)."""
        if name.startswith("|"):
            return self.paths.get(name) or self.nodes.get(name.rsplit("|", 1)[-1])
        if name.startswith(":"):
            return self.defaults.get(name) or self.nodes.get(name[1:])
        return self.nodes.get(name)

    def children(self, node):
        return [n for n in self.order if n.parent is node]

    def path(self, node):
        parts = []
        n = node
        while n is not None:
            parts.append(n.name)
            n = n.parent
        return "|" + "|".join(reversed(parts))

    def incoming(self, node_name, attr=None):
        """Connections into ``node_name`` (optionally its attribute ``attr`` or ``attr[...]``): [(src, dst)]."""
        out = []
        for src, dst, _f in self.connections:
            n, _, a = dst.partition(".")
            if _strip(n) != node_name:
                continue
            if attr is None or a == attr or a.startswith(attr + "[") or a.startswith(attr + "."):
                out.append((src, dst))
        return out

    def outgoing(self, node_name, attr=None):
        out = []
        for src, dst, _f in self.connections:
            n, _, a = src.partition(".")
            if _strip(n) != node_name:
                continue
            if attr is None or a == attr or a.startswith(attr + "[") or a.startswith(attr + "."):
                out.append((src, dst))
        return out


def _strip(n):
    """``|grp|pCube1`` / ``:time1`` -> the node's short name."""
    return n.rsplit("|", 1)[-1].lstrip(":")


def _flags(tokens, i, spec):
    """Parse ``-flag value`` pairs from ``tokens[i:]``; ``spec`` = {flag: number of values}. (flags, positional)."""
    flags, pos = {}, []
    while i < len(tokens):
        t = tokens[i]
        if not isinstance(t, Str) and len(t) > 1 and t[0] == "-" and t[1].isalpha():
            name = t[1:]
            n = spec.get(name, 1)
            vals = tokens[i + 1:i + 1 + n]
            flags.setdefault(name, []).append(vals[0] if n == 1 and vals else (vals if n else True))
            i += 1 + n
        else:
            pos.append(t)
            i += 1
    return flags, pos


_SETATTR_FLAGS = {"k": 1, "l": 1, "s": 1, "type": 1, "typ": 1, "ch": 1, "cb": 1, "av": 0, "c": 0, "ca": 1}
_ADDATTR_FLAGS = {"ci": 1, "sn": 1, "ln": 1, "nn": 1, "at": 1, "dt": 1, "dv": 1, "min": 1, "max": 1, "smn": 1,
                  "smx": 1, "k": 1, "h": 1, "en": 1, "p": 1, "nc": 1, "uac": 1, "m": 0, "im": 1, "r": 1, "w": 1,
                  "s": 1, "uaf": 0, "is": 1, "ct": 1, "fnn": 1, "multi": 0, "hasMinValue": 1,
                  "hasMaxValue": 1, "usedAsColor": 0, "keyable": 1, "attributeType": 1, "dataType": 1,
                  "longName": 1, "shortName": 1, "defaultValue": 1, "parent": 1, "numberOfChildren": 1,
                  "niceName": 1, "enumName": 1, "hidden": 1, "cachedInternally": 1, "minValue": 1, "maxValue": 1}
_CREATE_FLAGS = {"n": 1, "p": 1, "s": 0, "ss": 0, "name": 1, "parent": 1, "shared": 0, "skipSelect": 0}


def parse(text):
    """The ``Scene`` of a .ma text."""
    sc = Scene()
    m = re.match(r"//Maya ASCII (\S+) scene", text)
    if m:
        sc.version = m.group(1)
    cur = None
    for k, st in enumerate(statements(text)):
        cmd = st[0]
        if cmd == "setAttr":
            if cur is None:
                continue
            flags, pos = _flags(st, 1, _SETATTR_FLAGS)
            if not pos:
                continue
            attr = pos[0]
            values = pos[1:]
            target = cur
            if not attr.startswith("."):          # setAttr "node.attr" ...
                n, _, a = attr.partition(".")
                target = sc.node(n) or cur
                attr = "." + a
            typ = flags.get("type", flags.get("typ", [None]))[0]
            target.attrs.append(SetAttr(attr[1:], typ, values, flags))
        elif cmd == "createNode":
            flags, pos = _flags(st, 1, _CREATE_FLAGS)
            typ = pos[0] if pos else "unknown"
            name = (flags.get("n") or flags.get("name") or [typ + "1"])[0]
            parent_name = (flags.get("p") or flags.get("parent") or [None])[0]
            parent = sc.node(parent_name) if parent_name else None
            node = Node(typ, str(name), parent, shared="s" in flags or "shared" in flags, order=k)
            sc.nodes[node.name] = node
            sc.order.append(node)
            sc.paths[sc.path(node)] = node
            if node.shared and not name.startswith(":"):
                sc.defaults[":" + node.name] = node
            cur = node
        elif cmd == "connectAttr":
            flags, pos = _flags(st, 1, {"f": 0, "na": 0, "l": 1, "lock": 1, "force": 0, "nextAvailable": 0})
            if len(pos) >= 2:
                sc.connections.append((str(pos[0]), str(pos[1]), flags))
        elif cmd == "addAttr":
            if cur is None:
                continue
            flags, _pos = _flags(st, 1, _ADDATTR_FLAGS)
            cur.added.append({k2: v[0] if isinstance(v, list) and len(v) == 1 else v for k2, v in flags.items()})
        elif cmd == "select":
            flags, pos = _flags(st, 1, {"ne": 0, "r": 0, "noExpand": 0, "add": 0})
            if pos:
                name = str(pos[0])
                node = sc.node(name)
                if node is None:
                    node = Node("default", name.lstrip(":"), order=k)
                    sc.defaults[name if name.startswith(":") else ":" + name] = node
                cur = node
        elif cmd == "rename":
            flags, pos = _flags(st, 1, {"uid": 1, "is": 0})
            if pos and cur is not None and len(pos) == 1 and "uid" not in flags:
                sc.nodes.pop(cur.name, None)
                cur.name = str(pos[0])
                sc.nodes[cur.name] = cur
        elif cmd == "currentUnit":
            flags, _pos = _flags(st, 1, {"l": 1, "a": 1, "t": 1, "linear": 1, "angle": 1, "time": 1})
            for short, long in (("l", "linear"), ("a", "angle"), ("t", "time")):
                v = flags.get(short) or flags.get(long)
                if v:
                    sc.units[long] = str(v[0])
        elif cmd == "fileInfo":
            if len(st) >= 3:
                sc.file_info[str(st[1])] = str(st[2])
        elif cmd == "requires":
            sc.requires.append([str(t) for t in st[1:]])
        elif cmd == "relationship":
            sc.relationships.append([str(t) for t in st[1:]])
        elif cmd == "parent":
            sc.parents.append(st[1:])
        elif cmd == "file":
            sc.references.append(st[1:])
        elif cmd in ("lockNode", "dataStructure", "applyMetadata", "setAttr", "disconnectAttr", "deleteAttr"):
            continue
        else:
            sc.warnings.append(f"skipped: {cmd}")
    return sc


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return parse(fh.read())


# --- typed data ----------------------------------------------------------------------------------------------------

def poly_faces(values):
    """``-type "polyFaces"`` data: [{"edges": [...], "holes": [[...]], "uv": {set: [uv ids]}}] per face."""
    faces = []
    i, n = 0, len(values)
    cur = None
    while i < n:
        t = values[i]
        if t == "f":
            cnt = int(values[i + 1])
            cur = {"edges": [int(v) for v in values[i + 2:i + 2 + cnt]], "holes": [], "uv": {}, "hole_uv": {}}
            faces.append(cur)
            i += 2 + cnt
        elif t == "h":
            cnt = int(values[i + 1])
            cur["holes"].append([int(v) for v in values[i + 2:i + 2 + cnt]])
            i += 2 + cnt
        elif t == "mu":
            uvset = int(values[i + 1])
            cnt = int(values[i + 2])
            ids = [int(v) for v in values[i + 3:i + 3 + cnt]]
            if cur["holes"]:
                cur["hole_uv"].setdefault(uvset, []).append(ids)
            else:
                cur["uv"][uvset] = ids
            i += 3 + cnt
        elif t in ("mc", "fc"):
            # colour indices: mc <set> <count> ids / fc <count> ids
            if t == "mc":
                cnt = int(values[i + 2])
                i += 3 + cnt
            else:
                cnt = int(values[i + 1])
                i += 2 + cnt
        else:
            i += 1
    return faces


def nurbs_curve(values):
    """``-type "nurbsCurve"`` data: {degree, spans, form, rational, dim, knots, cvs}."""
    v = [num(x) for x in values]
    degree, spans, form, rational, dim = int(v[0]), int(v[1]), int(v[2]), bool(v[3]), int(v[4])
    nk = int(v[5])
    knots = [float(x) for x in v[6:6 + nk]]
    i = 6 + nk
    ncv = int(v[i])
    i += 1
    per = dim + (1 if rational else 0)
    cvs = [[float(x) for x in v[i + k * per:i + (k + 1) * per]] for k in range(ncv)]
    return {"degree": degree, "spans": spans, "form": form, "rational": rational, "dim": dim, "knots": knots,
            "cvs": cvs}


def component_list(values):
    """``-type "componentList" N "f[0:2]" ...`` -> the component strings."""
    if not values:
        return []
    return [str(v) for v in values[1:]]


def counted(values, cast=float):
    """``-type "Int32Array" N v ...`` / doubleArray / stringArray -> list."""
    if not values:
        return []
    n = int(num(values[0]))
    return [cast(num(v)) if cast is not str else str(v) for v in values[1:1 + n]]
