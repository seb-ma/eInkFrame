#!/usr/bin/env python3
"""Generate the 3D model of the Adafruit MPR121 breakout, on its M2 standoffs.

Plan dimensions come from the footprint; part heights are estimates. The origin
is the one of the footprint. The two pin headers are separate KiCad models.

The two other models of 3dmodels/ (IT8951 HAT, framed display) come from
https://github.com/seb-ma/eink-frame-ha (hardware/lib/make_models.py).

Requires CadQuery (https://github.com/CadQuery/cadquery):
    python3 make_mpr121.py
"""

from pathlib import Path

import cadquery as cq

BOTTOM = 9.5  # socket and pin header
TOP = BOTTOM + 1.6
HOLES = [(x, -7.15) for x in (-14.0, 14.0)]

BLACK = cq.Color(0.08, 0.08, 0.09)
CHIP = cq.Color(0.2, 0.2, 0.22)
NYLON = cq.Color(0.9, 0.9, 0.88)


def cylinder(x, y, z0, z1, diameter):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(diameter / 2).extrude(z1 - z0)


board = cq.Workplane("XY").workplane(offset=BOTTOM).rect(33.02, 19.3).extrude(TOP - BOTTOM).edges("|Z").fillet(2.5)
for x, y in HOLES:
    board = board.cut(cylinder(x, y, BOTTOM - 1, TOP + 1, 2.2))
chip = cq.Workplane("XY").workplane(offset=TOP).rect(3, 3).extrude(0.6)

assembly = cq.Assembly(name="adafruit_mpr121")
assembly.add(board, name="board", color=BLACK)
assembly.add(chip, name="chip", color=CHIP)
for index, (x, y) in enumerate(HOLES):
    standoff = cylinder(x, y, 0, BOTTOM, 4.0).cut(cylinder(x, y, -1, BOTTOM + 1, 2.0))
    assembly.add(standoff, name=f"standoff_{index}", color=NYLON)
assembly.export(str(Path(__file__).parent / "3dmodels" / "adafruit_mpr121.step"))
