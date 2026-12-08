# SPDX-License-Identifier: Apache-2.0
"""可拆手机与独立供电底座的概念模型，单位为毫米。

Concept geometry in mm for a removable phone and an independently powered dock.
"""
from math import atan, degrees
from pathlib import Path

import cadquery as cq

WIDTH, DEPTH = 170.0, 108.0
FRONT, BACK = 23.0, 46.0
CORNER, WALL, FOOT, JOINT = 16.0, 2.3, 2.0, 5.6
SLOPE = (BACK - FRONT) / DEPTH
ANGLE = degrees(atan(SLOPE))
OUTPUT = Path(__file__).resolve().parent


def box(x, y, z, dx, dy, dz):
    return cq.Workplane("XY").box(dx, dy, dz, centered=False).translate((x, y, z))


def rounded(x, y, z, dx, dy, dz, radius, axis="Z"):
    return box(x, y, z, dx, dy, dz).edges("|" + axis).fillet(radius)


def cylinder(x, y, z, radius, depth):
    return cq.Workplane("XY").workplane(offset=z).center(x, y).circle(radius).extrude(depth)


def wedge(low, top_offset=0):
    points = [(0, low), (DEPTH, low), (DEPTH, BACK - top_offset), (0, FRONT - top_offset)]
    return cq.Workplane("YZ").polyline(points).close().extrude(WIDTH)


def seat_plane(part):
    return part.rotate((0, 0, 0), (1, 0, 0), ANGLE).translate((WIDTH / 2, DEPTH / 2, (FRONT + BACK) / 2))


def at_front(part, x, z, depth=0):
    return part.rotate((0, 0, 0), (1, 0, 0), -90).translate((x, depth, z))


outer = rounded(0, 0, 0, WIDTH, DEPTH, BACK + 1, CORNER)
inner = rounded(WALL, WALL, JOINT - 1, WIDTH - 2 * WALL, DEPTH - 2 * WALL, BACK + 1, CORNER - WALL)
shell = outer.intersect(wedge(JOINT)).faces(">Z").edges().fillet(2.4)
shell = shell.cut(inner.intersect(wedge(JOINT - 1, WALL)))
lower = outer.intersect(box(0, 0, FOOT, WIDTH, DEPTH, JOINT - FOOT)).faces("<Z").edges().fillet(.8)

# 托盘从上方开口装入，侧边指槽露出手机边缘。
# The carrier slides down through the top opening. Side notches expose the phone edges.
seat_x, seat_y = 80.6, 40.6
rim = rounded(-seat_x, -seat_y, -10.1, 2 * seat_x, 2 * seat_y, 9.8, 11.8)
nest = rounded(-79.5, -39.5, -8.2, 159, 79, 12, 9.2)
camera_clearance = rounded(-76, 10, -11.1, 39, 27, 5, 5)
camera_pocket = rounded(-77, 9, -12.4, 41, 29, 2.5, 5.5).cut(camera_clearance)
carrier = rim.cut(nest).cut(camera_clearance).union(camera_pocket)
opening = rounded(-80.8, -40.8, -4.5, 161.6, 81.6, 8, 12)
shell = shell.cut(seat_plane(opening))
for x in (-87, 73):
    notch = rounded(x, -13, -6.1, 14, 26, 8, 4)
    carrier = carrier.cut(notch)
    shell = shell.cut(seat_plane(notch))

# 短托唇承受侧向力，磁铁负责对位。
# Identify the low edge by touch. This small lip carries shear while the magnets align.
lip = rounded(-23, -40.25, -7.7, 46, 1.05, 2.0, .4)
carrier = seat_plane(carrier.union(lip))
coil = seat_plane(cylinder(0, 0, -12.9, 25, 2.6))
magnet_ring = cylinder(0, 0, -12.9, 29, 2.6).cut(cylinder(0, 0, -13, 26, 3))
magnet_ring = seat_plane(magnet_ring)

# 通用手机及保护壳包络，底面由托盘支撑。
# Generic phone and case envelope. Its lower face bears on the carrier.
phone_shape = rounded(-79, -39, -8.2, 158, 78, 9.6, 8.5)
phone_shape = phone_shape.union(rounded(-73, 12, -10.45, 30, 21, 2.25, 4))
phone = seat_plane(phone_shape)

for x, aperture_width, height, radius in [(141, 9.8, 3.8, 1.8), (105, 9.8, 3.8, 1.8),
                                           (69, 9.8, 3.8, 1.8), (30, 14.2, 7.2, .7)]:
    cutout = rounded(x - aperture_width / 2, DEPTH - 6, 14 - height / 2,
                     aperture_width, 8, height, radius, axis="Y")
    shell = shell.cut(cutout)
shell = shell.cut(rounded(23, DEPTH - 6, 25, 14, 8, 12, 1.5, axis="Y"))

button_axis = cylinder(0, 0, 0, 4, 5).rotate((0, 0, 0), (0, 1, 0), 90)
shell = shell.cut(button_axis.translate((WIDTH - 4, 33, 13)))
button = cylinder(0, 0, 0, 3.85, 2.2).rotate((0, 0, 0), (0, 1, 0), 90)
button = button.translate((WIDTH - 2.2, 33, 13))

marks = []
for phase in range(-2, 3):
    disk = cylinder(0, 0, 0, 2.2, .09)
    if abs(phase) == 2:
        disk = disk.cut(cylinder(-phase * .72, 0, -1, 2.2, 2))
    elif phase:
        disk = disk.intersect(box(-3 if phase < 0 else 0, -3, -1, 3, 6, 2))
    x = WIDTH / 2 + phase * 7.8
    shell = shell.cut(at_front(disk, x, 12, -.01))
    mark = at_front(disk, x, 12, .005).intersect(box(0, 0, 0, WIDTH, .08, BACK))
    marks.append(mark.val())
logo = cq.Compound.makeCompound(marks)

feet = cq.Compound.makeCompound([
    cylinder(x, y, 0, 4.7, FOOT).val()
    for x in (13, WIDTH - 13) for y in (14, DEPTH - 14)
])

power = box(14, 34, 8, 39, 49, 9)
control = box(119, 31, 8, 35, 45, 10)
io = box(19, 94, 8, 133, 10.5, 10)
spreader = rounded(12, 33, JOINT, 43, 51, 2, 2)
dc_input = box(23, 101, 25, 14, 4.6, 11.5)
components = [
    ("Upper_Shell", shell, (.847, .839, .816)),
    ("Lower_Cover", lower, (.735, .729, .710)),
    ("Removable_Carrier", carrier, (.29, .29, .29)),
    ("Coil_Envelope", coil, (.66, .38, .24)),
    ("Magnetic_Alignment_Envelope", magnet_ring, (.39, .40, .43)),
    ("Phone_With_Case_Envelope", phone, (.12, .13, .15)),
    ("Pairing_Button", button, (.42, .41, .39)),
    ("Moon_Phase_Logo", logo, (.44, .44, .44)),
    ("Foot_Pads", feet, (.21, .21, .22)),
    ("PD_Power_Board_Envelope", power, (.21, .37, .28)),
    ("Controller_Board_Envelope", control, (.21, .37, .28)),
    ("Rear_USB_Board_Envelope", io, (.21, .37, .28)),
    ("DC_Input_Envelope", dc_input, (.20, .20, .21)),
    ("Heat_Spreader_Envelope", spreader, (.64, .66, .70)),
]

assembly = cq.Assembly(name="Moon_Phase_V6")
parts = {}
for name, part, color in components:
    solid = part.val() if isinstance(part, cq.Workplane) else part
    assert solid.isValid() and solid.Volume() > 0, name
    assert name != "Removable_Carrier" or len(solid.Solids()) == 1, name
    parts[name] = solid
    assembly.add(part, name=name, color=cq.Color(*color))

checks = [("Upper_Shell", name) for name in parts if name != "Upper_Shell"]
checks.extend((part, other) for part in ("Phone_With_Case_Envelope", "Removable_Carrier")
              for other in ("PD_Power_Board_Envelope", "Controller_Board_Envelope", "Rear_USB_Board_Envelope",
                            "DC_Input_Envelope", "Coil_Envelope", "Magnetic_Alignment_Envelope"))
checks.append(("Phone_With_Case_Envelope", "Removable_Carrier"))
for first, second in checks:
    overlap = parts[first].intersect(parts[second]).Volume()
    assert overlap < .025, (first, second, round(overlap, 4))

bounds = assembly.toCompound().BoundingBox()
assert abs(bounds.xlen - WIDTH) < .001 and abs(bounds.ylen - DEPTH) < .001
assembly.export(str(OUTPUT / "Moon-Phase-V6-assembly.step"))
print(f"已检查 {len(parts)} 个组件，装配尺寸 {bounds.xlen:.2f} × {bounds.ylen:.2f} × {bounds.zlen:.2f} mm。")
print(f"Checked {len(parts)} entries. Assembly {bounds.xlen:.2f} × {bounds.ylen:.2f} × {bounds.zlen:.2f} mm.")
