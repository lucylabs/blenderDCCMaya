"""Boolean face order of two unit cubes, B offset by (t, t, t): the order of the corner triples vs t."""
from mhelp import *
from p35_bool_cut import run, cube
import sys
if __name__ == "__main__":
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 1.5, 2.0, 3.0):
        run('t%.2f' % t, cube(0, 0, 0), cube(t, t, t))
    for t in (0.3, 0.5, 0.7):
        run('ta%.2f' % t, cube(0, 0, 0), cube(t, t * .9, t * 1.1))
