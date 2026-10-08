"""Scenery: ground, trees, rocks, house, fence, pond. Edit/extend freely."""
import math
from common import *


def ground(size=40):
    c = collection("Scenery")
    g = prim("plane", c, material("Grass", (0.12, 0.35, 0.08), 0.9), scale=(size, size, 1), name="Ground")
    return g


def tree(loc, height=3.0, seed=0):
    c = collection("Scenery"); r = rng(seed)
    trunk = prim("cylinder", c, material("Bark", (0.25, 0.14, 0.07), 0.9), (loc[0], loc[1], height * 0.3),
                 (0.18, 0.18, height * 0.3), vertices=8)
    leaf = material("Leaves", (0.05, 0.4, 0.07), 0.8)
    parts = [trunk]
    for i in range(3):
        parts.append(prim("cone", c, leaf, (loc[0], loc[1], height * (0.6 + i * 0.3)),
                          rot=(0, 0, r.random()), radius1=1.3 - i * 0.35, depth=1.4, vertices=10))
    return join(parts, f"Tree_{seed}")


def rock(loc, size=0.6, seed=0):
    c = collection("Scenery"); r = rng(seed)
    o = prim("sphere", c, material("Rock", (0.35, 0.35, 0.37), 0.95), loc,
             (size * r.uniform(.8, 1.4), size * r.uniform(.8, 1.4), size * r.uniform(.5, .9)),
             name=f"Rock_{seed}", segments=12, ring_count=8)
    for v in o.data.vertices:  # lumpy
        v.co += Vector((r.uniform(-.08, .08), r.uniform(-.08, .08), r.uniform(-.08, .08)))
    return o


def house(loc=(0, 0, 0), w=5, d=4, h=3):
    c = collection("Scenery")
    x, y, z = loc
    walls = prim("cube", c, material("Plaster", (0.85, 0.8, 0.7)), (x, y, z + h / 2), (w / 2, d / 2, h / 2))
    roof = prim("cone", c, material("Roof", (0.5, 0.12, 0.08)), (x, y, z + h + 0.9),
                rot=(0, 0, math.radians(45)), radius1=max(w, d) * 0.75, depth=1.8, vertices=4)
    door = prim("cube", c, material("Door", (0.3, 0.17, 0.08)), (x, y - d / 2 - 0.01, z + 0.9), (0.45, 0.05, 0.9))
    win = prim("cube", c, material("Glass", (0.6, 0.8, 0.95), 0.05), (x + w / 4, y - d / 2 - 0.01, z + 1.7), (0.4, 0.05, 0.4))
    return join([walls, roof, door, win], "House")


def fence(start, end, posts=8):
    c = collection("Scenery"); wood = material("Wood", (0.45, 0.3, 0.15), 0.8)
    s, e = Vector(start), Vector(end); parts = []
    for i in range(posts):
        p = s.lerp(e, i / (posts - 1))
        parts.append(prim("cube", c, wood, (p.x, p.y, 0.5), (0.06, 0.06, 0.5)))
    mid = s.lerp(e, .5); ang = math.atan2(e.y - s.y, e.x - s.x)
    for z in (0.35, 0.75):
        parts.append(prim("cube", c, wood, (mid.x, mid.y, z), ((e - s).length / 2, 0.03, 0.05), rot=(0, 0, ang)))
    return join(parts, "Fence")


def pond(loc=(6, 5, 0.02), radius=2.5):
    return prim("cylinder", collection("Scenery"), material("Water", (0.05, 0.25, 0.5), 0.05), loc,
                (radius, radius, 0.02), name="Pond", vertices=32)


def build():
    r = rng(1)
    ground(); house((0, 0, 0)); pond(); fence((-6, -4), (6, -4))
    for i in range(12):
        x, y = r.uniform(-17, 17), r.uniform(-17, 17)
        if abs(x) < 5 and abs(y) < 5:
            continue
        tree((x, y, 0), r.uniform(2.5, 4.5), i)
    for i in range(8):
        rock((r.uniform(-15, 15), r.uniform(-15, 15), 0.2), r.uniform(.3, .8), i)
