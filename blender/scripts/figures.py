"""Figures: simple low-poly humanoid with named parts, ready to rig/pose."""
import math
from common import *


def humanoid(loc=(0, 0, 0), skin=(0.8, 0.6, 0.45), shirt=(0.15, 0.3, 0.7), pants=(0.1, 0.1, 0.15), name="Figure", height=1.8):
    c = collection("Figures"); s = height / 1.8; x, y, z = loc
    sk, sh, pa = material(f"{name}_skin", skin), material(f"{name}_shirt", shirt), material(f"{name}_pants", pants)
    P = lambda *a, **k: prim(*a, **k)
    parts = [
        P("sphere", c, sk, (x, y, z + 1.65 * s), (.12 * s, .13 * s, .14 * s)),                       # head
        P("cube", c, sh, (x, y, z + 1.22 * s), (.22 * s, .12 * s, .3 * s)),                           # torso
        P("cube", c, pa, (x, y, z + .8 * s), (.2 * s, .11 * s, .12 * s)),                              # hips
    ]
    for sx in (-1, 1):
        parts += [
            P("cylinder", c, sh, (x + sx * .31 * s, y, z + 1.2 * s), (.05 * s, .05 * s, .3 * s), vertices=10),  # arm
            P("sphere", c, sk, (x + sx * .31 * s, y, z + .88 * s), (.05 * s,) * 3),                              # hand
            P("cylinder", c, pa, (x + sx * .1 * s, y, z + .4 * s), (.08 * s, .08 * s, .4 * s), vertices=10),     # leg
            P("cube", c, material("Shoe", (.05, .05, .05)), (x + sx * .1 * s, y - .04 * s, z + .04 * s), (.08 * s, .13 * s, .04 * s)),
        ]
    return join(parts, name)


def build():
    humanoid((-2, -6, 0), name="Hero", shirt=(0.7, 0.1, 0.1))
    humanoid((0, -6, 0), name="Villager", shirt=(0.2, 0.5, 0.2), height=1.7)
    humanoid((2, -6, 0), name="Kid", shirt=(0.9, 0.7, 0.1), height=1.2)
