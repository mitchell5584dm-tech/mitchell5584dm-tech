"""Items: sword, shield, potion, chest, lantern, crate."""
import math
from common import *


def sword(loc=(0, 0, 0)):
    c = collection("Items"); x, y, z = loc
    steel, gold, leather = material("Steel", (.7, .7, .75), .25, 1), material("Gold", (.9, .7, .1), .3, 1), material("Leather", (.2, .1, .05), .8)
    return join([
        prim("cube", c, steel, (x, y, z + .55), (.04, .01, .45)),
        prim("cube", c, gold, (x, y, z + .1), (.15, .03, .025)),
        prim("cylinder", c, leather, (x, y, z), (.02, .02, .1), vertices=8),
        prim("sphere", c, gold, (x, y, z - .1), (.03, .03, .03)),
    ], "Sword")


def shield(loc=(0, 0, 0)):
    c = collection("Items"); x, y, z = loc
    return join([
        prim("cylinder", c, material("Wood", (.45, .3, .15), .8), (x, y, z), (.4, .4, .03), rot=(math.pi / 2, 0, 0), vertices=24),
        prim("sphere", c, material("Steel", (.7, .7, .75), .25, 1), (x, y - .03, z), (.1, .05, .1)),
        prim("torus", c, material("Gold", (.9, .7, .1), .3, 1), (x, y, z), rot=(math.pi / 2, 0, 0), major_radius=.4, minor_radius=.02),
    ], "Shield")


def potion(loc=(0, 0, 0), color=(0.8, 0.05, 0.3)):
    c = collection("Items"); x, y, z = loc
    glass = material("PotionGlass", (.8, .9, 1), .02)
    liquid = material("PotionLiquid", color, .1, emit=1.5)
    return join([
        prim("sphere", c, liquid, (x, y, z + .12), (.1, .1, .1)),
        prim("cylinder", c, glass, (x, y, z + .27), (.035, .035, .08), vertices=12),
        prim("cylinder", c, material("Cork", (.5, .35, .2), .9), (x, y, z + .37), (.04, .04, .03), vertices=12),
    ], "Potion")


def chest(loc=(0, 0, 0)):
    c = collection("Items"); x, y, z = loc
    wood, gold = material("ChestWood", (.35, .2, .08), .8), material("Gold", (.9, .7, .1), .3, 1)
    return join([
        prim("cube", c, wood, (x, y, z + .25), (.5, .3, .25)),
        prim("cylinder", c, wood, (x, y, z + .5), (.3, .5, .3), rot=(0, math.pi / 2, 0), vertices=16),
        prim("cube", c, gold, (x, y - .31, z + .42), (.05, .02, .07)),
    ], "Chest")


def lantern(loc=(0, 0, 0)):
    c = collection("Items"); x, y, z = loc
    return join([
        prim("cylinder", c, material("Iron", (.1, .1, .12), .5, 1), (x, y, z + .02), (.1, .1, .02), vertices=8),
        prim("cylinder", c, material("Flame", (1, .6, .15), .2, emit=8), (x, y, z + .15), (.06, .06, .12), vertices=8),
        prim("cone", c, material("Iron", (.1, .1, .12), .5, 1), (x, y, z + .32), radius1=.12, depth=.1, vertices=8),
    ], "Lantern")


def crate(loc=(0, 0, 0), size=.5):
    return prim("cube", collection("Items"), material("Crate", (.5, .35, .18), .85), (loc[0], loc[1], loc[2] + size), (size,) * 3, name="Crate")


def build():
    sword((-2, -4, .5)); shield((-1, -4, .5)); potion((0, -4, 0)); chest((1.5, -4, 0))
    lantern((3, -4, 0)); crate((4.5, -4, 0))
