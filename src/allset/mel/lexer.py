# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL tokenizer (Maya Embedded Language, as documented by Autodesk).

Tokens keep their source span and whether whitespace (or a comment) came before them: command syntax
(``polyCube -w 2 -n "x";``) builds its words from adjacent tokens (``pCube1.vtx[0:3]``, ``-w``, ``|grp|pCube1``), so the
parser needs the raw text and the gaps.
"""

import re

KEYWORDS = {"global", "proc", "if", "else", "for", "in", "while", "do", "switch", "case", "default", "break",
            "continue", "return", "int", "float", "string", "vector", "matrix"}
TYPES = ("int", "float", "string", "vector", "matrix")

_TOKEN = re.compile(r"""
 (?P<nl>\n)
|(?P<ws>[ \t\r\f\v]+)
|(?P<comment>//[^\n]*|/\*.*?\*/)
|(?P<str>"(?:[^"\\\n]|\\.)*")
|(?P<num>0[xX][0-9a-fA-F]+|(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?)
|(?P<var>\$[A-Za-z_]\w*)
|(?P<ident>[A-Za-z_]\w*)
|(?P<op><<|>>|\+\+|--|\+=|-=|\*=|/=|==|!=|<=|>=|&&|\|\||[-+*/%^<>=!?:;,.(){}\[\]`|&~@#'\\])
""", re.S | re.X)


class MelSyntaxError(Exception):
    def __init__(self, message, line=None, col=None):
        self.line, self.col = line, col
        where = f"Line {line}.{col}: " if line is not None else ""
        Exception.__init__(self, where + message)
        self.message = message


class Token:
    __slots__ = ("kind", "text", "start", "end", "line", "col", "ws")

    def __init__(self, kind, text, start, end, line, col, ws):
        self.kind, self.text, self.start, self.end, self.line, self.col, self.ws = kind, text, start, end, line, col, ws

    def __repr__(self):
        return f"Token({self.kind}, {self.text!r})"

    def is_op(self, text):
        return self.kind == "op" and self.text == text


_ESC = {"n": "\n", "t": "\t", "r": "\r", "\\": "\\", '"': '"', "'": "'", "0": "\0", "a": "\a", "b": "\b",
        "f": "\f", "v": "\v"}


def unquote(text):
    """The value of a MEL string literal (``"a\\nb"`` -> a, newline, b); unknown escapes keep the character."""
    body = text[1:-1]
    if "\\" not in body:
        return body
    out, i = [], 0
    while i < len(body):
        c = body[i]
        if c == "\\" and i + 1 < len(body):
            out.append(_ESC.get(body[i + 1], body[i + 1]))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def tokenize(source):
    """List of tokens of ``source`` (an ``eof`` token at the end)."""
    tokens = []
    pos, line, line_start, ws = 0, 1, 0, True
    n = len(source)
    match = _TOKEN.match
    while pos < n:
        m = match(source, pos)
        if m is None:
            ch = source[pos]
            if ch == '"':
                raise MelSyntaxError("Unterminated string", line, pos - line_start + 1)
            raise MelSyntaxError(f"Syntax error near '{ch}'", line, pos - line_start + 1)
        kind = m.lastgroup
        text = m.group()
        end = m.end()
        if kind == "nl":
            line += 1
            line_start = end
            ws = True
        elif kind in ("ws", "comment"):
            nls = text.count("\n")
            if nls:
                line += nls
                line_start = pos + text.rfind("\n") + 1
            ws = True
        else:
            tokens.append(Token(kind, text, pos, end, line, pos - line_start + 1, ws))
            ws = False
        pos = end
    tokens.append(Token("eof", "", n, n, line, n - line_start + 1, True))
    return tokens
