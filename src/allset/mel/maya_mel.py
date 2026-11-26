# SPDX-License-Identifier: GPL-3.0-or-later
"""``maya.mel`` for Python run in the kit (``import maya.mel as mel; mel.eval("polyCube -w 2")``): the session's
MEL interpreter. Errors raise RuntimeError like Maya's ("Error occurred during execution of MEL script")."""

from . import session
from .values import MelError, to_python


def mel_eval(source):
    """Run MEL and return the last statement's value as Python (int, float, str, list, tuple for a vector)."""
    it = session()
    try:
        return to_python(it.run(str(source)))
    except MelError as ex:
        where = f"line {ex.line}: " if ex.line else ""
        raise RuntimeError("Error occurred during execution of MEL script\n" + where + ex.message) from None


globals()["eval"] = mel_eval           # Maya's name (maya.mel.eval)
