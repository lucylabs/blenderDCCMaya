# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL interpreter: walks the parser's tree. No Python code is generated or run (extension review #40).

Scopes: the session's top level (variables of the Script Editor / Command Line persist between runs, like Maya's),
``global`` variables (seen in a proc only after ``global <type> $name;``), one frame per proc call with a scope per
``{}`` block. Arrays are passed to procs by reference (``appendStringArray($a, ...)`` changes ``$a``), assigned by value.
Command names resolve as: language built-ins (``library.py``), procs, the kit's ``maya.cmds`` look-alike
(``commands.py``), a ``<name>.mel`` file on the script path (Maya's auto-source), then ``unknown`` hooks.
"""

import math

from . import parser as P
from .lexer import MelSyntaxError
from .values import (Arr, Mat, MelError, Vec, array_type, convert, default, to_array, to_float, to_int, to_str,
                     to_vec, truth, type_of)


class Cell:
    __slots__ = ("type", "array", "value")

    def __init__(self, typ, array, value):
        self.type, self.array, self.value = typ, array, value

    def __repr__(self):
        return f"Cell({self.type}{'[]' if self.array else ''}, {self.value!r})"


class Flag(str):
    """A ``-flag`` word of command syntax."""
    __slots__ = ()


class Word(str):
    """A bare word of command syntax (``pCube1``, ``1.5``): a number or a string, as the command needs."""
    __slots__ = ()


class _Break(Exception):
    pass


class _Continue(Exception):
    pass


class _Return(Exception):
    def __init__(self, value):
        Exception.__init__(self)
        self.value = value


_NUMBER_WORD = None


def word_value(w):
    """A bare command word as a MEL value: an int / float literal as a number, else the text."""
    global _NUMBER_WORD
    if _NUMBER_WORD is None:
        import re
        _NUMBER_WORD = re.compile(r"^[+-]?(?:\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)$")
    if _NUMBER_WORD.match(w):
        if any(c in w for c in ".eE"):
            return float(w)
        return int(w)
    return str(w)


class Interpreter:
    def __init__(self, commands=None, output=None):
        self.globals = {}
        self.session = {}            # top-level variables (persist between runs)
        self.procs = {}
        self.frames = [[self.session]]
        self.commands = commands     # the host's commands (commands.ShimCommands) or None
        self.unknown = []            # hooks fn(interp, name, values) -> value or NotImplemented
        self.output = output         # fn(text) for print; default: stdout
        self.last = None
        self.deferred = []
        self.sourced = []            # files sourced (for whatIs)
        self.script_path = []        # extra folders searched by source / auto-source
        self.depth = 0
        self.call_stack = []         # proc names (for error messages)
        from . import library
        self.library = library.TABLE

    # --- running --------------------------------------------------------------------------------------------------
    def run(self, source, top=True):
        """Run MEL ``source`` at the top level; returns the value of the last statement (``maya.mel.eval``)."""
        try:
            tree = P.parse(source)
        except MelSyntaxError as ex:
            raise MelError(str(ex), ex.line) from None
        frames = self.frames
        self.frames = [[self.session]]
        self.last = None
        self.depth += 1
        try:
            self._hoist(tree.stmts)
            for s in tree.stmts:
                self.exec_stmt(s)
        except _Return as r:
            self.last = r.value
        except (_Break, _Continue):
            pass
        finally:
            self.depth -= 1
            self.frames = frames
        if top and self.depth == 0:
            self.run_deferred()
        return self.last

    def run_deferred(self):
        while self.deferred:
            src = self.deferred.pop(0)
            self.run(src, top=False)

    def _hoist(self, stmts):
        for s in stmts:
            if isinstance(s, P.Proc):
                self.procs[s.name] = s

    # --- scopes ---------------------------------------------------------------------------------------------------
    def lookup(self, name):
        for scope in reversed(self.frames[-1]):
            c = scope.get(name)
            if c is not None:
                return c
        return None

    def declare(self, name, typ, array, value, is_global=False):
        scope = self.frames[-1][-1]
        if is_global:
            c = self.globals.get(name)
            if c is None:
                c = Cell(typ, array, value)
                self.globals[name] = c
            elif value is not None and (c.type != typ or c.array != array):
                raise MelError(f'"{name}" is already declared as {c.type}{"[]" if c.array else ""}.')
            scope[name] = c
            return c
        c = scope.get(name)
        if c is not None and scope is self.session:
            # Maya keeps a top-level variable declared again (in a later run too): its type stays, the new value
            # is assigned to it ("string $n" then "int $n = 0; $n++" is an error on a string)
            if value is not None:
                self.assign_cell(c, value) if not (c.array and not array) else None
            return c
        c = Cell(typ, array, value)
        scope[name] = c
        return c

    # --- statements -----------------------------------------------------------------------------------------------
    def exec_block(self, stmts, new_scope=True):
        if new_scope:
            self.frames[-1].append({})
        try:
            for s in stmts:
                self.exec_stmt(s)
        finally:
            if new_scope:
                self.frames[-1].pop()

    def exec_stmt(self, s):
        t = type(s)
        try:
            if t is P.ExprStmt:
                self.last = self.ev(s.expr)
            elif t is P.Cmd:
                self.last = self.ev(s)
            elif t is P.Decl:
                self.exec_decl(s)
            elif t is P.Block:
                self.exec_block(s.stmts)
                self.last = None            # a block / loop / if has no value (maya.mel.eval of "{...}": None)
            elif t is P.If:
                if truth(self.ev(s.cond)):
                    self.exec_stmt(s.then)
                elif s.orelse is not None:
                    self.exec_stmt(s.orelse)
                self.last = None
            elif t is P.While:
                while truth(self.ev(s.cond)):
                    try:
                        self.exec_stmt(s.body)
                    except _Break:
                        break
                    except _Continue:
                        continue
                self.last = None
            elif t is P.DoWhile:
                while True:
                    try:
                        self.exec_stmt(s.body)
                    except _Break:
                        break
                    except _Continue:
                        pass
                    if not truth(self.ev(s.cond)):
                        break
                self.last = None
            elif t is P.For:
                self.exec_for(s)
                self.last = None
            elif t is P.ForIn:
                self.exec_for_in(s)
                self.last = None
            elif t is P.Switch:
                self.exec_switch(s)
                self.last = None
            elif t is P.Break:
                raise _Break()
            elif t is P.Continue:
                raise _Continue()
            elif t is P.Return:
                raise _Return(None if s.expr is None else self.ev(s.expr))
            elif t is P.Proc:
                self.procs[s.name] = s
            elif t is P.Empty:
                pass
            else:
                raise MelError(f"Unknown statement {t.__name__}")
        except MelError as ex:
            if ex.line is None:
                ex.line = s.line
            raise

    def exec_decl(self, s):
        for name, dims, init in s.items:
            if s.type == "matrix":
                rows, cols = 0, 0
                if dims:
                    rows = to_int(self.ev(dims[0])) if dims[0] is not None else 0
                    cols = to_int(self.ev(dims[1])) if len(dims) > 1 and dims[1] is not None else 0
                val = Mat.zeros(rows, cols)
                if init is not None:
                    v = self.ev(init)
                    if isinstance(v, Mat):
                        val = Mat([list(r) for r in v])
                    else:
                        raise MelError(f"Cannot convert data of type {type_of(v)} to type matrix.")
                self.declare(name, "matrix", False, val, s.is_global)
                continue
            array = dims is not None
            if s.is_global:
                existing = self.globals.get(name)
                if existing is not None:
                    c = self.declare(name, s.type, array, None, True)
                    if init is not None:
                        self.assign_cell(c, self.ev(init))
                    continue
            if array:
                val = Arr([], s.type)
                if dims and dims[0] is not None:
                    n = to_int(self.ev(dims[0]))
                    val.extend([default(s.type)] * n)
            else:
                val = default(s.type)
            if init is not None:
                v = self.ev(init)
                val = to_array(v, s.type) if array else convert(v, s.type)
            self.declare(name, s.type, array, val, s.is_global)

    def exec_for(self, s):
        self.frames[-1].append({})
        try:
            for i in s.init:
                self.exec_stmt(i)
            while s.cond is None or truth(self.ev(s.cond)):
                try:
                    self.exec_stmt(s.body)
                except _Break:
                    break
                except _Continue:
                    pass
                for e in s.step:
                    self.ev(e)
        finally:
            self.frames[-1].pop()

    def exec_for_in(self, s):
        seq = self.ev(s.seq)
        if not isinstance(seq, (Arr, list)):
            raise MelError("for-in needs an array")
        items = list(seq)
        etype = s.type or (seq.etype if isinstance(seq, Arr) else array_type(items))
        c = self.lookup(s.var)
        if c is None or s.type:
            c = self.declare(s.var, etype, False, default(etype))
        for item in items:
            c.value = convert(item, c.type)
            try:
                self.exec_stmt(s.body)
            except _Break:
                break
            except _Continue:
                continue

    def exec_switch(self, s):
        value = self.ev(s.expr)
        start = None
        for i, (case, _) in enumerate(s.cases):
            if case is not None and self.equal(value, self.ev(case)):
                start = i
                break
        if start is None:
            start = next((i for i, (case, _) in enumerate(s.cases) if case is None), None)
        if start is None:
            return
        try:
            for _, stmts in s.cases[start:]:
                self.exec_block(stmts, new_scope=False)
        except _Break:
            pass

    # --- expressions ----------------------------------------------------------------------------------------------
    def ev(self, e):
        t = type(e)
        if t is P.Lit:
            return e.value
        if t is P.Var:
            c = self.lookup(e.name)
            if c is None:
                raise MelError(f'"{e.name}" is an undeclared variable.', e.line)
            return c.value
        if t is P.Binary:
            return self.binary(e.op, self.ev(e.left), self.ev(e.right), e.line)
        if t is P.Call:
            return self.call_function(e)
        if t is P.Cmd:
            return self.call_command(e)
        if t is P.Assign:
            return self.assign(e)
        if t is P.Index:
            base = self.ev(e.base)
            i = to_int(self.ev(e.index))
            if isinstance(base, Mat):
                return base[i] if 0 <= i < len(base) else []
            if isinstance(base, Arr):
                if i < 0:
                    raise MelError("Array index out of range", e.line)
                return base[i] if i < len(base) else default(base.etype)
            if isinstance(base, list):                # a matrix row
                return base[i] if 0 <= i < len(base) else 0.0
            raise MelError(f"Cannot index data of type {type_of(base)}.", e.line)
        if t is P.Member:
            v = self.ev(e.base)
            if not isinstance(v, Vec):
                v = to_vec(v)
            return v["xyz".index(e.comp)]
        if t is P.Unary:
            v = self.ev(e.expr)
            if e.op == "-":
                if isinstance(v, Vec):
                    return Vec(-v[0], -v[1], -v[2])
                if isinstance(v, str):
                    raise MelError("Illegal operation \"-\" on data of type string.", e.line)
                if isinstance(v, Mat):
                    return Mat([[-c for c in r] for r in v])
                return -v
            if isinstance(v, str):
                raise MelError("Not (!) operator not valid for operand of type string.", e.line)
            return 0 if truth(v) else 1
        if t is P.Logic:
            a = truth(self.ev(e.left))
            if e.op == "&&":
                return 1 if a and truth(self.ev(e.right)) else 0
            return 1 if a or truth(self.ev(e.right)) else 0
        if t is P.Cond:
            return self.ev(e.then) if truth(self.ev(e.cond)) else self.ev(e.orelse)
        if t is P.ArrLit:
            items = [self.ev(x) for x in e.items]
            flat = []
            for x in items:
                if isinstance(x, Arr):
                    flat.extend(x)
                else:
                    flat.append(x)
            et = array_type(flat)
            return Arr([convert(x, et) for x in flat], et)
        if t is P.VecLit:
            vals = [to_float(self.ev(x)) for x in e.items]
            if len(vals) != 3:
                if len(vals) == 1:
                    return Mat([vals])
                return Mat([vals])
            return Vec(*vals)
        if t is P.MatLit:
            return Mat([[to_float(self.ev(x)) for x in row] for row in e.rows])
        if t is P.IncDec:
            old = self.ev(e.target)
            new = self.binary("+" if e.op == "++" else "-", old, 1, e.line)
            self.store(e.target, new)
            return new if e.prefix else old
        if t is P.Cast:
            return convert(self.ev(e.expr), e.type)
        raise MelError(f"Cannot evaluate {t.__name__}", getattr(e, "line", None))

    def equal(self, a, b):
        return self.binary("==", a, b) == 1

    def binary(self, op, a, b, line=None):
        ta, tb = type(a), type(b)
        # fast paths
        if (ta is int or ta is float) and (tb is int or tb is float):
            if op == "+":
                return a + b
            if op == "-":
                return a - b
            if op == "*":
                return a * b
            if op == "/":
                if b == 0:
                    if ta is int and tb is int:
                        raise MelError("Divide by zero.", line)
                    return math.copysign(math.inf, a) if a else math.nan
                if ta is int and tb is int:
                    q = abs(a) // abs(b)
                    return q if (a >= 0) == (b >= 0) else -q
                return a / b
            if op == "%":
                if b == 0:
                    raise MelError("Divide by zero.", line)
                if ta is int and tb is int:
                    return int(math.fmod(a, b))
                return math.fmod(a, b)
            if op == "==":
                return int(a == b)
            if op == "!=":
                return int(a != b)
            if op == "<":
                return int(a < b)
            if op == "<=":
                return int(a <= b)
            if op == ">":
                return int(a > b)
            if op == ">=":
                return int(a >= b)
            if op == "^":
                raise MelError(f'Illegal operation "^" on data of type {type_of(a)}.', line)
        if isinstance(a, bool):
            a = int(a)
        if isinstance(b, bool):
            b = int(b)
        if isinstance(a, (Arr, list)) and not isinstance(a, (Vec, Mat)) or \
                isinstance(b, (Arr, list)) and not isinstance(b, (Vec, Mat)):
            if op in ("==", "!=") and isinstance(a, list) and isinstance(b, list):
                same = list(a) == list(b)
                return int(same if op == "==" else not same)
            raise MelError(f'Illegal operation "{op}" on data of type {type_of(a if isinstance(a, list) else b)}.',
                           line)
        if isinstance(a, str) or isinstance(b, str):
            if op == "+":
                return to_str(a) + to_str(b)
            if op == "==":
                return int(to_str(a) == to_str(b))
            if op == "!=":
                return int(to_str(a) != to_str(b))
            raise MelError(f'Illegal operation "{op}" on data of type string.', line)
        if isinstance(a, Mat) or isinstance(b, Mat):
            return self._matrix_op(op, a, b, line)
        if isinstance(a, Vec) or isinstance(b, Vec):
            va = a if isinstance(a, Vec) else None
            vb = b if isinstance(b, Vec) else None
            if op == "+":
                va, vb = to_vec(a), to_vec(b)
                return Vec(va[0] + vb[0], va[1] + vb[1], va[2] + vb[2])
            if op == "-":
                va, vb = to_vec(a), to_vec(b)
                return Vec(va[0] - vb[0], va[1] - vb[1], va[2] - vb[2])
            if op == "*":
                if va is not None and vb is not None:
                    return va[0] * vb[0] + va[1] * vb[1] + va[2] * vb[2]
                v, s = (va, to_float(b)) if va is not None else (vb, to_float(a))
                return Vec(v[0] * s, v[1] * s, v[2] * s)
            if op == "/":
                if vb is not None:
                    raise MelError('Illegal operation "/" on data of type vector.', line)
                s = to_float(b)
                if s == 0:
                    raise MelError("Divide by zero.", line)
                return Vec(va[0] / s, va[1] / s, va[2] / s)
            if op == "^":
                va, vb = to_vec(a), to_vec(b)
                return Vec(va[1] * vb[2] - va[2] * vb[1], va[2] * vb[0] - va[0] * vb[2],
                           va[0] * vb[1] - va[1] * vb[0])
            if op in ("==", "!="):
                same = to_vec(a) == to_vec(b)
                return int(same if op == "==" else not same)
            if op in ("<", "<=", ">", ">="):
                return self.binary(op, to_float(a), to_float(b), line)
            raise MelError(f'Illegal operation "{op}" on data of type vector.', line)
        return self.binary(op, to_float(a) if not isinstance(a, int) else a,
                           to_float(b) if not isinstance(b, int) else b, line)

    def _matrix_op(self, op, a, b, line):
        if op == "*" and isinstance(a, Mat) and isinstance(b, Mat):
            return Mat([[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
                        for i in range(len(a))])
        if op in ("+", "-") and isinstance(a, Mat) and isinstance(b, Mat):
            sign = 1 if op == "+" else -1
            return Mat([[x + sign * y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)])
        if op == "*":
            m, s = (a, to_float(b)) if isinstance(a, Mat) else (b, to_float(a))
            return Mat([[x * s for x in r] for r in m])
        if op in ("==", "!="):
            same = list(map(list, a)) == list(map(list, b)) if isinstance(b, Mat) and isinstance(a, Mat) else False
            return int(same if op == "==" else not same)
        raise MelError(f'Illegal operation "{op}" on data of type matrix.', line)

    # --- assignment -----------------------------------------------------------------------------------------------
    def assign_cell(self, c, v):
        if c.array:
            c.value = to_array(v, c.type)
        elif c.type == "matrix":
            if not isinstance(v, Mat):
                raise MelError(f"Cannot convert data of type {type_of(v)} to type matrix.")
            c.value = Mat([list(r) for r in v])
        else:
            c.value = convert(v, c.type)
        return c.value

    def assign(self, e):
        v = self.ev(e.value)
        if e.op != "=":
            cur = self.ev(e.target)
            ctype = type_of(cur)
            if ctype in ("int", "float", "string", "vector"):
                v = convert(v, ctype)
            v = self.binary(e.op[0], cur, v, e.line)
        return self.store(e.target, v)

    def store(self, target, v):
        t = type(target)
        if t is P.Var:
            c = self.lookup(target.name)
            if c is None:
                typ = type_of(v)
                if v is None:
                    raise MelError("Cannot assign a command that returns nothing to an undeclared variable.",
                                   target.line)
                if typ.endswith("[]"):
                    c = self.declare(target.name, typ[:-2], True, Arr([], typ[:-2]))
                else:
                    c = self.declare(target.name, typ, False, default(typ) if typ != "matrix" else Mat())
            return self.assign_cell(c, v)
        if t is P.Index:
            if type(target.base) is P.Index:          # $m[i][j] = v on a matrix
                c = self._cell(target.base.base)
                if not isinstance(c.value, Mat):
                    raise MelError("Only matrices take two indices.", target.line)
                i = to_int(self.ev(target.base.index))
                j = to_int(self.ev(target.index))
                m = c.value
                if not (0 <= i < len(m) and 0 <= j < len(m[i])):
                    raise MelError("Matrix index out of range.", target.line)
                m[i][j] = to_float(v)
                return m[i][j]
            name = target.base.name if type(target.base) is P.Var else None
            c = self.lookup(name) if name else None
            if c is None:
                if name is None:
                    raise MelError("Cannot assign to this expression.", target.line)
                typ = type_of(v)
                etype = typ[:-2] if typ.endswith("[]") else typ
                c = self.declare(name, etype, True, Arr([], etype))
            if not c.array:
                raise MelError(f'"{name}" is not an array.', target.line)
            i = to_int(self.ev(target.index))
            if i < 0:
                raise MelError("Array index out of range.", target.line)
            arr = c.value
            if i >= len(arr):
                arr.extend([default(c.type)] * (i + 1 - len(arr)))
            arr[i] = convert(v, c.type)
            return arr[i]
        if t is P.Member:
            c = self._cell(target.base)
            vec = list(to_vec(c.value))
            vec["xyz".index(target.comp)] = to_float(v)
            c.value = Vec(*vec)
            return vec["xyz".index(target.comp)]
        raise MelError("Cannot assign to this expression.", target.line)

    def _cell(self, e):
        if type(e) is not P.Var:
            raise MelError("Cannot assign to this expression.", e.line)
        c = self.lookup(e.name)
        if c is None:
            raise MelError(f'"{e.name}" is an undeclared variable.', e.line)
        return c

    # --- calls ----------------------------------------------------------------------------------------------------
    def call_function(self, e):
        """``name(args)`` function syntax."""
        name = e.name
        if name in ("catch", "catchQuiet"):
            return self.catch(e.args[0] if e.args else None, quiet=name == "catchQuiet", line=e.line)
        args = [self.ev(a) for a in e.args]
        return self.invoke(name, args, e.line, func=True)

    def call_command(self, e):
        """``name -flag value word ...`` command syntax."""
        name = e.name
        if name in ("catch", "catchQuiet") and e.args and e.args[0][0] == "expr":
            return self.catch(e.args[0][1], quiet=name == "catchQuiet", line=e.line)
        items = []
        for kind, a in e.args:
            if kind == "flag":
                items.append(Flag(a))
            elif kind == "word":
                items.append(Word(a))
            elif kind == "str":
                items.append(a)
            else:
                v = self.ev(a)
                if type(v) is str and P.is_flag(v) and " " not in v:
                    v = Flag(v)             # a flag held in a variable ("string $f = \"-r\"; move $f 1 0 0")
                items.append(v)
        return self.invoke(name, items, e.line, func=False)

    def catch(self, expr, quiet, line):
        if expr is None:
            return 0
        try:
            self.ev(expr)
        except MelError as ex:
            if not quiet:
                self.report_error(ex)
            return 1
        return 0

    def report_error(self, ex):
        self.emit(f"// Error: {ex.message} //\n" if not str(ex.message).startswith("//") else ex.message + "\n",
                  kind="ERROR")

    def emit(self, text, kind="OUTPUT"):
        if self.output is not None:
            self.output(text, kind)
        else:
            print(text, end="")

    def invoke(self, name, args, line=None, func=True):
        """Call command / proc / built-in ``name`` with evaluated ``args`` (command syntax: ``Flag`` / ``Word``
        items as well)."""
        proc = self.procs.get(name)
        if proc is not None:
            return self.call_proc(proc, args, line)
        fn = self.library.get(name)
        if fn is not None:
            if not func:
                args = [word_value(a) if type(a) is Word else (str(a) if type(a) is Flag else a) for a in args]
            try:
                return fn(self, *args)
            except MelError:
                raise
            except TypeError as ex:
                raise MelError(f"Wrong number of arguments on call to {name}.", line) from ex
        if self.commands is not None and self.commands.has(name):
            return self.commands.call(self, name, args, func)
        if self.auto_source(name):
            proc = self.procs.get(name)
            if proc is not None:
                return self.call_proc(proc, args, line)
        for hook in self.unknown:
            r = hook(self, name, args)
            if r is not NotImplemented:
                return r
        raise MelError(f'Cannot find procedure "{name}".', line)

    def call_proc(self, proc, args, line=None):
        params = proc.params
        if len(args) != len(params):
            raise MelError(f"Wrong number of arguments on call to {proc.name}.", line)
        scope = {}
        for (ptype, pname, parray), a in zip(params, args):
            if type(a) is Word:
                a = str(a) if ptype == "string" else word_value(a)
            elif type(a) is Flag:
                a = str(a)
            if parray:
                if isinstance(a, Arr) and a.etype == ptype:
                    scope[pname] = Cell(ptype, True, a)             # by reference
                else:
                    if not isinstance(a, (Arr, list)):
                        raise MelError(f"Cannot convert data of type {type_of(a)} to type {ptype}[].", line)
                    scope[pname] = Cell(ptype, True, to_array(a, ptype))
            elif ptype == "matrix":
                scope[pname] = Cell("matrix", False, a)
            else:
                if isinstance(a, Arr):
                    raise MelError(f"Cannot convert data of type {type_of(a)} to type {ptype}.", line)
                scope[pname] = Cell(ptype, False, convert(a, ptype))
        if len(self.call_stack) > 500:
            raise MelError("Stack overflow: too many nested proc calls.", line)
        self.frames.append([scope])
        self.call_stack.append(proc.name)
        try:
            self.exec_block(proc.body.stmts, new_scope=False)
            value = None
        except _Return as r:
            value = r.value
        except (_Break, _Continue):
            value = None
        finally:
            self.frames.pop()
            self.call_stack.pop()
        if proc.rtype is None:
            return None
        if proc.rarray:
            return to_array(value, proc.rtype)
        if proc.rtype == "matrix":
            return value
        return convert(value, proc.rtype) if value is not None else default(proc.rtype)

    # --- source / auto-source -------------------------------------------------------------------------------------
    def find_script(self, name):
        import os
        if os.path.isabs(name):
            return name if os.path.isfile(name) else None
        for d in self.search_path():
            p = os.path.join(d, name)
            if os.path.isfile(p):
                return p
        return name if os.path.isfile(name) else None

    def search_path(self):
        import os
        dirs = list(self.script_path)
        env = os.environ.get("MAYA_SCRIPT_PATH")
        if env:
            dirs += [d for d in env.split(os.pathsep) if d]
        return dirs

    def source_file(self, path):
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        self.sourced.append(path)
        return self.run(text, top=False)

    def auto_source(self, name):
        path = self.find_script(name + ".mel")
        if path is None:
            return False
        self.source_file(path)
        return name in self.procs

    # --- values for hosts -----------------------------------------------------------------------------------------
    def get_var(self, name):
        c = self.session.get(name) or self.globals.get(name)
        return None if c is None else c.value
