# SPDX-License-Identifier: GPL-3.0-or-later
"""MEL (Maya Embedded Language) in the kit: tokenizer, parser and interpreter (``lexer``, ``parser``, ``interp``,
``library``), command syntax mapped onto the kit's ``maya.cmds`` look-alike (``commands``), ``maya.mel`` for
Python code (``maya_mel``), Maya ASCII scenes (``ma_reader`` / ``ma_writer``).

The interpreter walks a syntax tree; it never generates or runs Python code (extension review #40). One session
interpreter (``session()``) serves the Command Line, the Script Editor's MEL tab, ``maya.mel.eval`` and Run MEL File,
so variables and procs persist between runs like in Maya.
"""

_SESSION = {}


def session():
    """The session's MEL interpreter (created on first use)."""
    it = _SESSION.get("interp")
    if it is None:
        from .commands import ShimCommands
        from .interp import Interpreter
        it = Interpreter(commands=ShimCommands())
        _SESSION["interp"] = it
    return it


def reset():
    _SESSION.clear()


def run(source, interp=None):
    """Run MEL ``source``; returns (value, error message or None, printed lines [(kind, text)])."""
    from .values import MelError
    it = interp or session()
    lines = []
    old = it.output

    def out(text, kind="OUTPUT"):
        lines.append((kind, text))
        print(text, end="")
    it.output = out
    try:
        value = it.run(source)
        return value, None, lines
    except MelError as ex:
        where = f"line {ex.line}: " if ex.line else ""
        return None, where + ex.message, lines
    except RecursionError:
        return None, "Stack overflow", lines
    finally:
        it.output = old
