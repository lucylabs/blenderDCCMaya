# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL parser: tokens (``lexer.tokenize``) -> a tree of small node classes the interpreter walks.

Grammar after Autodesk's MEL documentation: declarations (``int $i = 1, $a[] = {1, 2};``, ``global string $g;``,
``matrix $m[2][2]``), expressions (C operators, ``^`` cross product, ``<<1, 2, 3>>`` vectors, ``{...}`` arrays,
``(int)`` casts, ``$v.x`` components), if / else, switch / case / default, for, for-in, while, do-while, break,
continue, return, ``[global] proc [type[]] name(type $a, type $b[]) {...}``, function syntax ``size($a)``, command
syntax ``polyCube -w 2 -n "box";`` and backquotes `` `ls -sl` ``.
"""

from .lexer import TYPES, MelSyntaxError, tokenize, unquote


class Node:
    __slots__ = ("line",)


def _node(name, fields):
    def __init__(self, *args, line=0):
        for f, a in zip(fields, args):
            setattr(self, f, a)
        self.line = line

    def __repr__(self):
        return f"{name}(" + ", ".join(repr(getattr(self, f)) for f in fields) + ")"
    return type(name, (Node,), {"__slots__": tuple(fields), "__init__": __init__, "__repr__": __repr__,
                                "fields": tuple(fields)})


Block = _node("Block", ["stmts"])
Decl = _node("Decl", ["type", "is_global", "items"])          # items: [(name, dims or None, init)]
ExprStmt = _node("ExprStmt", ["expr"])
If = _node("If", ["cond", "then", "orelse"])
While = _node("While", ["cond", "body"])
DoWhile = _node("DoWhile", ["body", "cond"])
For = _node("For", ["init", "cond", "step", "body"])
ForIn = _node("ForIn", ["var", "type", "seq", "body"])
Switch = _node("Switch", ["expr", "cases"])                    # cases: [(value expr or None, [stmts])]
Break = _node("Break", [])
Continue = _node("Continue", [])
Return = _node("Return", ["expr"])
Proc = _node("Proc", ["is_global", "rtype", "rarray", "name", "params", "body"])   # params: [(type, name, array)]
Empty = _node("Empty", [])

Lit = _node("Lit", ["value"])
Var = _node("Var", ["name"])
Index = _node("Index", ["base", "index"])
Member = _node("Member", ["base", "comp"])
VecLit = _node("VecLit", ["items"])
MatLit = _node("MatLit", ["rows"])
ArrLit = _node("ArrLit", ["items"])
Unary = _node("Unary", ["op", "expr"])
Binary = _node("Binary", ["op", "left", "right"])
Logic = _node("Logic", ["op", "left", "right"])
Cond = _node("Cond", ["cond", "then", "orelse"])
Assign = _node("Assign", ["op", "target", "value"])
IncDec = _node("IncDec", ["op", "target", "prefix"])
Call = _node("Call", ["name", "args"])
Cmd = _node("Cmd", ["name", "args"])        # args: [("flag", "-w") / ("word", "pCube1") / ("str", "x") / ("expr", node)]
Cast = _node("Cast", ["type", "expr"])

CONSTANTS = {"true": 1, "false": 0, "on": 1, "off": 0, "yes": 1, "no": 0}
ASSIGN_OPS = ("=", "+=", "-=", "*=", "/=")
STATEMENT_WORDS = {"if", "while", "do", "for", "switch", "break", "continue", "return", "global", "proc", "else",
                   "case", "default", "in"}
_FLAG_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_")


def is_flag(word):
    return len(word) > 1 and word[0] == "-" and word[1] in _FLAG_CHARS


class Parser:
    def __init__(self, source):
        self.toks = tokenize(source)
        self.i = 0

    # --- token helpers ------------------------------------------------------------------------------------------
    def peek(self, k=0):
        j = self.i + k
        return self.toks[j] if j < len(self.toks) else self.toks[-1]

    def next(self):
        t = self.toks[self.i]
        if t.kind != "eof":
            self.i += 1
        return t

    def at_op(self, text, k=0):
        t = self.peek(k)
        return t.kind == "op" and t.text == text

    def at_word(self, text, k=0):
        t = self.peek(k)
        return t.kind == "ident" and t.text == text

    def error(self, tok=None, message="Syntax error"):
        tok = tok or self.peek()
        return MelSyntaxError(message, tok.line, tok.col)

    def call_follows(self, k):
        """``name(`` right after the name (no space): function syntax; ``name (expr)`` is command syntax."""
        t = self.peek(k)
        return t.kind == "op" and t.text == "(" and not t.ws

    def expect_op(self, text):
        t = self.peek()
        if not (t.kind == "op" and t.text == text):
            raise self.error(t)
        return self.next()

    def end_statement(self):
        t = self.peek()
        if t.kind == "op" and t.text == ";":
            self.next()
            return
        if t.kind == "eof" or (t.kind == "op" and t.text == "}"):
            return                 # lenient: the last statement of a script / block without ";"
        raise self.error(t)

    # --- statements --------------------------------------------------------------------------------------------
    def parse_program(self):
        stmts = []
        while self.peek().kind != "eof":
            stmts.append(self.statement())
        return Block(stmts, line=1)

    def block(self):
        line = self.expect_op("{").line
        stmts = []
        while not self.at_op("}"):
            if self.peek().kind == "eof":
                raise self.error(message="Syntax error: missing }")
            stmts.append(self.statement())
        self.next()
        return Block(stmts, line=line)

    def statement(self):
        t = self.peek()
        line = t.line
        if t.kind == "op":
            if t.text == ";":
                self.next()
                return Empty(line=line)
            if t.text == "{":
                return self.block()
        if t.kind == "ident":
            w = t.text
            if w == "global":
                if self.at_word("proc", 1):
                    self.next()
                    return self.proc(True)
                self.next()
                if not (self.peek().kind == "ident" and self.peek().text in TYPES):
                    raise self.error()
                d = self.declaration(True)
                self.end_statement()
                return d
            if w == "proc":
                return self.proc(False)
            if w in TYPES and self.peek(1).kind == "var":
                d = self.declaration(False)
                self.end_statement()
                return d
            if w == "if":
                self.next()
                self.expect_op("(")
                cond = self.expression()
                self.expect_op(")")
                then = self.statement()
                orelse = None
                if self.at_word("else"):
                    self.next()
                    orelse = self.statement()
                return If(cond, then, orelse, line=line)
            if w == "while":
                self.next()
                self.expect_op("(")
                cond = self.expression()
                self.expect_op(")")
                return While(cond, self.statement(), line=line)
            if w == "do":
                self.next()
                body = self.statement()
                if not self.at_word("while"):
                    raise self.error()
                self.next()
                self.expect_op("(")
                cond = self.expression()
                self.expect_op(")")
                self.end_statement()
                return DoWhile(body, cond, line=line)
            if w == "for":
                return self.for_statement()
            if w == "switch":
                return self.switch()
            if w == "break":
                self.next()
                self.end_statement()
                return Break(line=line)
            if w == "continue":
                self.next()
                self.end_statement()
                return Continue(line=line)
            if w == "return":
                self.next()
                expr = None
                if not (self.at_op(";") or self.at_op("}") or self.peek().kind == "eof"):
                    expr = self.expression()
                self.end_statement()
                return Return(expr, line=line)
            if w not in STATEMENT_WORDS and w not in CONSTANTS and not self.call_follows(1):
                cmd = self.command(("op", ";"))
                self.end_statement()
                return cmd
        expr = self.expression()
        self.end_statement()
        return ExprStmt(expr, line=line)

    def proc(self, is_global):
        line = self.next().line          # "proc"
        rtype, rarray = None, False
        t = self.peek()
        if t.kind == "ident" and t.text in TYPES and self.peek(1).kind in ("ident", "op"):
            # "proc string name(" or "proc string[] name(" (a proc may also be called "string"... not supported)
            if self.peek(1).kind == "ident" or (self.at_op("[", 1) and self.at_op("]", 2)):
                rtype = self.next().text
                if self.at_op("["):
                    self.next()
                    self.expect_op("]")
                    rarray = True
        name = self.next()
        if name.kind != "ident":
            raise self.error(name)
        self.expect_op("(")
        params = []
        while not self.at_op(")"):
            pt = self.next()
            if pt.kind != "ident" or pt.text not in TYPES:
                raise self.error(pt)
            pv = self.next()
            if pv.kind != "var":
                raise self.error(pv)
            arr = False
            if self.at_op("["):
                self.next()
                self.expect_op("]")
                arr = True
                if pt.text == "matrix" and self.at_op("["):
                    self.next()
                    self.expect_op("]")
            params.append((pt.text, pv.text, arr))
            if self.at_op(","):
                self.next()
            elif not self.at_op(")"):
                raise self.error()
        self.next()
        body = self.block()
        return Proc(is_global, rtype, rarray, name.text, params, body, line=line)

    def declaration(self, is_global):
        t = self.next()
        typ = t.text
        items = []
        while True:
            v = self.next()
            if v.kind != "var":
                raise self.error(v)
            dims = None
            while self.at_op("["):
                self.next()
                dims = dims if dims is not None else []
                if self.at_op("]"):
                    dims.append(None)
                else:
                    dims.append(self.expression())
                self.expect_op("]")
            init = None
            if self.at_op("="):
                self.next()
                init = self.expression()
            items.append((v.text, dims, init))
            if self.at_op(","):
                self.next()
                continue
            break
        return Decl(typ, is_global, items, line=t.line)

    def for_statement(self):
        line = self.next().line
        self.expect_op("(")
        # for ($x in $array) / for (string $x in $array)
        k = 0
        typ = None
        if self.peek().kind == "ident" and self.peek().text in TYPES and self.peek(1).kind == "var":
            k = 1
        if self.peek(k).kind == "var" and self.at_word("in", k + 1):
            if k:
                typ = self.next().text
            var = self.next().text
            self.next()        # in
            seq = self.expression()
            self.expect_op(")")
            return ForIn(var, typ, seq, self.statement(), line=line)
        init = []
        if not self.at_op(";"):
            if self.peek().kind == "ident" and self.peek().text in TYPES and self.peek(1).kind == "var":
                init.append(self.declaration(False))
            else:
                init.append(ExprStmt(self.expression(), line=line))
                while self.at_op(","):
                    self.next()
                    init.append(ExprStmt(self.expression(), line=line))
        self.expect_op(";")
        cond = None if self.at_op(";") else self.expression()
        self.expect_op(";")
        step = []
        if not self.at_op(")"):
            step.append(self.expression())
            while self.at_op(","):
                self.next()
                step.append(self.expression())
        self.expect_op(")")
        return For(init, cond, step, self.statement(), line=line)

    def switch(self):
        line = self.next().line
        self.expect_op("(")
        expr = self.expression()
        self.expect_op(")")
        self.expect_op("{")
        cases = []
        while not self.at_op("}"):
            t = self.peek()
            if t.kind == "eof":
                raise self.error(t)
            if self.at_word("case"):
                self.next()
                value = self.expression()
                self.expect_op(":")
                cases.append((value, []))
            elif self.at_word("default"):
                self.next()
                self.expect_op(":")
                cases.append((None, []))
            else:
                if not cases:
                    raise self.error(t)
                cases[-1][1].append(self.statement())
        self.next()
        return Switch(expr, cases, line=line)

    # --- command syntax -------------------------------------------------------------------------------------------
    def command(self, end):
        """``name arg arg ...`` up to ``;`` (or the closing backquote when ``end`` is the backquote)."""
        name_tok = self.next()
        name = name_tok.text
        # a namespace or "::" -qualified name is not a MEL command name; Maya's "-" in names isn't allowed either
        args = []
        while True:
            t = self.peek()
            if t.kind == "eof":
                break
            if t.kind == "op" and (t.text == end[1] or t.text in (";", "}")):
                break
            args.append(self.command_arg())
        return Cmd(name, args, line=name_tok.line)

    def command_arg(self):
        t = self.peek()
        if t.kind == "str":
            self.next()
            return ("str", unquote(t.text))
        if t.kind == "var":
            return ("expr", self.postfix(self.primary(), command=True))
        if t.kind == "op" and t.text in ("(", "{", "<<", "`"):
            if t.text == "(":
                self.next()
                e = self.expression()
                self.expect_op(")")
                return ("expr", e)
            return ("expr", self.primary())
        # a word: adjacent tokens (no whitespace between) up to the next gap
        start = t
        self.next()
        last = start
        while True:
            n = self.peek()
            if n.ws or n.kind in ("eof", "str", "var"):
                break
            if n.kind == "op" and n.text in (";", "`", "}"):
                break
            self.next()
            last = n
        text = self.src_text(start, last)
        if is_flag(text):
            return ("flag", text)
        return ("word", text)

    def src_text(self, a, b):
        return self._source[a.start:b.end]

    # --- expressions ----------------------------------------------------------------------------------------------
    def expression(self):
        left = self.ternary()
        t = self.peek()
        if t.kind == "op" and t.text in ASSIGN_OPS:
            if not isinstance(left, (Var, Index, Member)):
                raise self.error(t)
            self.next()
            return Assign(t.text, left, self.expression(), line=t.line)
        return left

    def ternary(self):
        c = self.logic_or()
        if self.at_op("?"):
            t = self.next()
            a = self.expression()
            self.expect_op(":")
            b = self.expression()
            return Cond(c, a, b, line=t.line)
        return c

    def logic_or(self):
        left = self.logic_and()
        while self.at_op("||"):
            t = self.next()
            left = Logic("||", left, self.logic_and(), line=t.line)
        return left

    def logic_and(self):
        left = self.equality()
        while self.at_op("&&"):
            t = self.next()
            left = Logic("&&", left, self.equality(), line=t.line)
        return left

    def equality(self):
        left = self.relation()
        while self.peek().kind == "op" and self.peek().text in ("==", "!="):
            t = self.next()
            left = Binary(t.text, left, self.relation(), line=t.line)
        return left

    def relation(self):
        left = self.additive()
        while self.peek().kind == "op" and self.peek().text in ("<", "<=", ">", ">="):
            t = self.next()
            left = Binary(t.text, left, self.additive(), line=t.line)
        return left

    def additive(self):
        left = self.multiplicative()
        while self.peek().kind == "op" and self.peek().text in ("+", "-"):
            t = self.next()
            left = Binary(t.text, left, self.multiplicative(), line=t.line)
        return left

    def multiplicative(self):
        left = self.unary()
        while self.peek().kind == "op" and self.peek().text in ("*", "/", "%", "^"):
            t = self.next()
            left = Binary(t.text, left, self.unary(), line=t.line)
        return left

    def unary(self):
        t = self.peek()
        if t.kind == "op":
            if t.text in ("-", "!", "+"):
                self.next()
                e = self.unary()
                if t.text == "+":
                    return e
                if t.text == "-" and isinstance(e, Lit) and isinstance(e.value, (int, float)):
                    return Lit(-e.value, line=t.line)
                return Unary(t.text, e, line=t.line)
            if t.text in ("++", "--"):
                self.next()
                target = self.unary()
                return IncDec(t.text, target, True, line=t.line)
            if t.text == "(" and self.peek(1).kind == "ident" and self.peek(1).text in TYPES and self.at_op(")", 2):
                self.next()
                typ = self.next().text
                self.next()
                return Cast(typ, self.unary(), line=t.line)
        return self.postfix(self.primary())

    def postfix(self, e, command=False):
        while True:
            t = self.peek()
            if t.kind != "op":
                return e
            if t.text == "[" and not (command and t.ws):
                self.next()
                idx = self.expression()
                self.expect_op("]")
                e = Index(e, idx, line=t.line)
            elif t.text == "." and not t.ws and self.peek(1).kind == "ident" and self.peek(1).text in ("x", "y", "z"):
                self.next()
                e = Member(e, self.next().text, line=t.line)
            elif t.text in ("++", "--") and not command:
                self.next()
                e = IncDec(t.text, e, False, line=t.line)
            else:
                return e

    def primary(self):
        t = self.next()
        k = t.kind
        if k == "num":
            txt = t.text
            if txt[:2] in ("0x", "0X"):
                return Lit(int(txt, 16), line=t.line)
            if "." in txt or "e" in txt or "E" in txt:
                return Lit(float(txt), line=t.line)
            return Lit(int(txt), line=t.line)
        if k == "str":
            return Lit(unquote(t.text), line=t.line)
        if k == "var":
            return Var(t.text, line=t.line)
        if k == "ident":
            if self.at_op("("):
                self.next()
                args = []
                while not self.at_op(")"):
                    args.append(self.expression())
                    if self.at_op(","):
                        self.next()
                    elif not self.at_op(")"):
                        raise self.error()
                self.next()
                return Call(t.text, args, line=t.line)
            if t.text in CONSTANTS:
                return Lit(CONSTANTS[t.text], line=t.line)
            raise self.error(t)
        if k == "op":
            if t.text == "(":
                e = self.expression()
                self.expect_op(")")
                return e
            if t.text == "{":
                items = []
                while not self.at_op("}"):
                    items.append(self.expression())
                    if self.at_op(","):
                        self.next()
                    elif not self.at_op("}"):
                        raise self.error()
                self.next()
                return ArrLit(items, line=t.line)
            if t.text == "<<":
                rows = [[]]
                while not self.at_op(">>"):
                    rows[-1].append(self.ternary())
                    if self.at_op(","):
                        self.next()
                    elif self.at_op(";"):
                        self.next()
                        rows.append([])
                    elif not self.at_op(">>"):
                        raise self.error()
                self.next()
                if len(rows) == 1:
                    return VecLit(rows[0], line=t.line)
                return MatLit(rows, line=t.line)
            if t.text == "`":
                if self.peek().kind != "ident":
                    raise self.error()
                if self.call_follows(1):         # `size($a)` : function syntax inside backquotes
                    e = self.primary()
                    self.expect_op("`")
                    return e
                cmd = self.command(("op", "`"))
                self.expect_op("`")
                return cmd
        raise self.error(t)


def parse(source):
    p = Parser(source)
    p._source = source
    return p.parse_program()
