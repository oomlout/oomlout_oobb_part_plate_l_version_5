import copy
import math
import oobb
import yaml
import os
import scad_help

def main(**kwargs):
    make_scad(**kwargs)

def make_scad(**kwargs):
    typ = scad_help.get_typ(**kwargs)
    oomp_mode = "project"
    #oomp_mode = "oobb"
    filt = kwargs.get("filter", "")
    build_variables = scad_help.get_build_variables(typ, filter=filt)
    if True:
        kwargs.setdefault("filter", build_variables["filter"])
        kwargs.setdefault("save_type", build_variables["save_type"])
        kwargs.setdefault("navigation", build_variables["navigation"])
        kwargs.setdefault("overwrite", build_variables["overwrite"])
        kwargs.setdefault("modes", build_variables["modes"])
        kwargs["oomp_mode"] = oomp_mode
        kwargs.setdefault("oomp_run", build_variables["oomp_run"])
    parts = get_parts(kwargs, oomp_mode)
    
    kwargs["parts"] = parts

    scad_help.make_parts(**kwargs)

    if kwargs["navigation"]:
        oobb_style = False  
        sort = scad_help.get_navigation_sort(oobb_style=oobb_style)
        scad_help.generate_navigation(sort=sort)

def get_parts(kwargs, oomp_mode):
    parts = []    

    #load parts from parts/folder/working.yaml
    parts_directory = os.path.join(os.path.dirname(__file__), "parts")
    if not os.path.isdir(parts_directory):
        return parts

    for folder in sorted(os.listdir(parts_directory)):
        if kwargs.get("filter", "") not in folder:
            continue
        folder_path = os.path.join(parts_directory, folder)
        if not os.path.isdir(folder_path):
            continue

        working_yaml_path = os.path.join(folder_path, "working.yaml")
        if not os.path.isfile(working_yaml_path):
            continue

        with open(working_yaml_path, "r", encoding="utf-8") as infile:
            loaded_part = yaml.safe_load(infile)

        if not isinstance(loaded_part, dict):
            continue

        oobb_details = loaded_part.get("oobb_details")
        if not isinstance(oobb_details, dict):
            continue

        part = loaded_part

        part_kwargs = copy.deepcopy(kwargs)
        part_kwargs.update(copy.deepcopy(loaded_part.get("kwargs", {})))
        part_kwargs.update(copy.deepcopy(oobb_details))
        part_kwargs.pop("printed_pieces", None)
        part_kwargs.update(copy.deepcopy(kwargs))
        part["kwargs"] = part_kwargs
        part["oobb_name"] = part.get("oobb_name", oobb_details.get("oobb_name", "default"))

        if oomp_mode == "oobb":
            part["kwargs"]["oomp_size"] = part["oobb_name"]

        parts.append(part)


    return parts

def get_base(thing, **kwargs):

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("depth", 3)                    
    rot = kwargs.get("rot", [0, 0, 0])
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")
    


    #add plate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_plate"    
        p3["depth"] = depth
        #p3["holes"] = True         uncomment to include default holes
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb.append_full(thing,**p3)
    
    #add holes seperate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "p"
        p3["shape"] = f"oobb_holes"
        p3["both_holes"] = True  
        p3["depth"] = depth
        p3["holes"] = "perimeter"
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb.append_full(thing,**p3)

    #add a test screw_countersunk
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "p"
        p3["shape"] = f"screw_countersunk"
        p3["depth"] = depth
        p3["radius_name"] = "m3"
        pos1 = copy.deepcopy(pos)         
        pos1[2] += depth
        p3["pos"] = pos1
        p3["m"] = "#"
        oobb.append_full(thing,**p3)

    if prepare_print:
        scad_help.prepare_base_for_print(thing, pos, **kwargs)


def get_plate_l(thing, **kwargs):
    """Draw an L plate using the same two-leg construction as the old part."""
    if kwargs.get("arc_style"):
        return get_plate_l_angle(thing, **kwargs)
    if kwargs.get("bracket_style") == "upright":
        return get_upright_plate_bracket_l(thing, **kwargs)
    if kwargs.get("bracket_style") == "flat":
        return get_flat_plate_bracket_l(thing, **kwargs)

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("depth", kwargs.get("thickness", 3))
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")

    # These two arms predate the shared library's change to a 7 mm radius.
    radius = kwargs.get("corner_radius", 5)

    # Left upright leg.
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = "oobb_plate"
    p3["width"] = 1
    p3["depth"] = depth
    p3["radius"] = radius
    leg_pos = copy.deepcopy(pos)
    leg_pos[0] -= (width - 1) / 2 * 15
    p3["pos"] = [leg_pos]
    oobb.append_full(thing, **p3)

    # Bottom leg.
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = "oobb_plate"
    p3["height"] = 1
    p3["depth"] = depth
    p3["radius"] = radius
    leg_pos = copy.deepcopy(pos)
    leg_pos[1] -= (height - 1) / 2 * 15
    p3["pos"] = [leg_pos]
    oobb.append_full(thing, **p3)

    # Hole cuts stay on the exposed top and left faces, leaving the inside
    # corner as the solid join between the two legs.
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "p"
    p3["shape"] = "oobb_holes"
    p3["depth"] = depth
    if extra == "":
        p3["both_holes"] = True
        p3["holes"] = ["top", "left"]
    p3["pos"] = copy.deepcopy(pos)
    oobb.append_full(thing, **p3)

    if prepare_print:
        scad_help.prepare_base_for_print(thing, pos, **kwargs)


def get_plat_l(thing, **kwargs):
    """Compatibility alias for the historical misspelling."""
    return get_plate_l(thing, **kwargs)


def _append_bracket_arm(thing, length, cross_depth, thickness, origin, rot):
    """Add one solid rounded-rectangle bracket flange."""
    oobb.append_full(
        thing,
        type="positive",
        shape="rounded_rectangle",
        size=[length, cross_depth, thickness],
        pos=origin,
        radius=5,
        rot=rot,
    )


BRACKET_HOLE_RADII = {
    "m3": 1.8,
    "m6": 3.25,
}
BRACKET_HOLE_EDGE_CLEARANCE = 3.0
BRACKET_HOLE_OVERHANG = 7.5


def _get_bracket_hole_candidates(
        count, direction, rot, face_origin, first_hole_distance=7.5):
    """Return alternating OOBB and OOBE hole definitions for one flange."""
    candidates = []
    for index in range(count * 2 - 1):
        distance = first_hole_distance + index * 7.5
        position = [
            face_origin[0] + direction[0] * distance,
            face_origin[1] + direction[1] * distance,
            face_origin[2] + direction[2] * distance,
        ]
        candidates.append({
            "pos": position,
            "rot": rot,
            "radius_name": "m6" if index % 2 == 0 else "m3",
        })
    return candidates


def _filter_bracket_holes(candidates, existing_holes=(), edge_clearance=BRACKET_HOLE_EDGE_CLEARANCE):
    """Keep candidates that leave material between their and existing hole edges.

    The normal 7.5 mm OOBB/OOBE pitch within a flange is intentional.  This
    routine is therefore used to compare a later flange against an already
    accepted one, keeping the first flange authoritative at the shared corner.
    """
    accepted = []
    for candidate in candidates:
        candidate_radius = BRACKET_HOLE_RADII[candidate["radius_name"]]
        for existing in existing_holes:
            existing_radius = BRACKET_HOLE_RADII[existing["radius_name"]]
            separation = math.dist(candidate["pos"], existing["pos"])
            if separation < candidate_radius + existing_radius + edge_clearance:
                break
        else:
            accepted.append(candidate)
    return accepted


def _append_bracket_holes(thing, holes, depth=3):
    """Add the already-clearance-checked bracket hole definitions."""
    for hole in holes:
        oobb.append_full(
            thing,
            type="negative",
            shape="oobb_hole",
            pos=hole["pos"],
            depth=hole.get("depth", depth),
            radius_name=hole["radius_name"],
            rot=hole["rot"],
        )


ADJUSTABLE_INCREMENT_STEP_DEG = 15
ADJUSTABLE_HUB_WALL = 3.0
ADJUSTABLE_EDGE_WALL = 3.0
ADJUSTABLE_SLOT_STEP_MM = 1.0
ADJUSTABLE_SPOKE_STEP_DEG = 3.0
ADJUSTABLE_SPOKE_WIDTH = 3.0
ADJUSTABLE_BEAM_RIM_INSET = 0.5
ADJUSTABLE_HUB_MEET_TOLERANCE = 2.0


def _get_arc_radius_name(arc_radius):
    """Match the locking hole to the OOBB grid: m6 on the 15 mm pitch, m3
    on the 7.5 mm half-pitch, mirroring the alternating plate holes."""
    steps = round(arc_radius / 7.5)
    return "m6" if steps % 2 == 0 else "m3"


def _get_arc_increment_angles(angle_max):
    """Locking holes every 15 degrees, inset from both ends of the sweep:
    15 through 75 for the 90 degree parts, 15 through 165 for the 180s."""
    return list(
        range(
            ADJUSTABLE_INCREMENT_STEP_DEG,
            angle_max,
            ADJUSTABLE_INCREMENT_STEP_DEG,
        )
    )


def _get_arc_slot_positions(arc_radius, angle_max):
    """Hole centers every ~1 mm of arc so their union reads as a smooth
    slot, spanning the same 15-to-max-minus-15 range as the increments so
    the standard OOBB holes at the sweep ends stay intact."""
    start = ADJUSTABLE_INCREMENT_STEP_DEG
    start_radians = math.radians(start)
    span = math.radians(angle_max - 2 * start)
    count = max(2, int(span * arc_radius / ADJUSTABLE_SLOT_STEP_MM) + 1)
    positions = []
    for index in range(count):
        angle = start_radians + span * index / (count - 1)
        positions.append(
            [
                round(arc_radius * math.cos(angle), 6),
                round(arc_radius * math.sin(angle), 6),
                0,
            ]
        )
    return positions


def _get_sector_spoke_angles(angle_max, hub_radius):
    """Spoke rotations covering the sweep at steps fine enough that the
    overlapping bars read as one solid fan out to the hub radius: the arc
    gap between spokes stays under the spoke width everywhere."""
    step = math.degrees(0.8 * ADJUSTABLE_SPOKE_WIDTH / hub_radius)
    step = min(ADJUSTABLE_SPOKE_STEP_DEG, step)
    count = max(2, round(angle_max / step) + 1)
    return [angle_max * index / (count - 1) for index in range(count)]


def _get_adjustable_strip_end(width):
    """X extent of the strip, matching the flat bracket arm convention."""
    return width * 15 - 8


def _get_hub_radius(arc_radius, width):
    """Fan circle size: a wall past the arc, nudged out to meet the strip
    end only when the two are already close (the shorter parts); the
    longer ones keep the compact arc-sized circle."""
    radius_name = _get_arc_radius_name(arc_radius)
    hub = arc_radius + BRACKET_HOLE_RADII[radius_name] + ADJUSTABLE_HUB_WALL
    strip_end = _get_adjustable_strip_end(width)
    if strip_end - hub <= ADJUSTABLE_HUB_MEET_TOLERANCE:
        return max(hub, strip_end)
    return hub


def _get_angle_beam_end(width, hub_radius, angle_max):
    """End of the angled beam: the full strip length for the 180 degree
    variants; for the 90 degree ones it stops just inside the fan rim so
    the beam's rounded top stays concealed by the circle."""
    if angle_max > 90:
        return _get_adjustable_strip_end(width)
    return hub_radius - ADJUSTABLE_BEAM_RIM_INSET


def _fits_in_arc_sector(x, y, hole_radius, hub_radius, angle_max, strip_end):
    """True when a hole at (x, y) keeps a wall to every sector edge."""
    wall = ADJUSTABLE_EDGE_WALL
    angle = math.degrees(math.atan2(y, x))
    if angle < 0 or angle > angle_max:
        return False
    if math.hypot(x, y) > hub_radius - hole_radius - wall:
        return False
    theta = math.radians(angle_max)
    if abs(x * math.sin(theta) - y * math.cos(theta)) < hole_radius + wall:
        return False
    # The 0 degree edge only counts where the strip does not cover it.
    if not (-7 <= x <= strip_end and abs(y) <= 7.5):
        if y < hole_radius + wall:
            return False
    return True


def _fits_on_beam(along, across, hole_radius, beam_end):
    """True when a hole keeps a wall to a 1-unit wide beam's edges, given
    the hole's position along/across the beam's centerline."""
    wall = ADJUSTABLE_EDGE_WALL
    return (
        abs(across) <= 7.5 - hole_radius - wall
        and -7 + hole_radius + wall <= along <= beam_end - hole_radius - wall
    )


def _fits_on_strip(x, y, hole_radius, strip_end):
    """True when a hole at (x, y) keeps a wall to the strip edges."""
    return _fits_on_beam(x, y, hole_radius, strip_end)


def _fits_on_angle_beam(x, y, hole_radius, angle_max, beam_end):
    """True when a hole keeps a wall to the angled beam's edges."""
    theta = math.radians(angle_max)
    along = x * math.cos(theta) + y * math.sin(theta)
    across = -x * math.sin(theta) + y * math.cos(theta)
    return _fits_on_beam(along, across, hole_radius, beam_end)


def _get_grid_holes_in_shape(width, hub_radius, angle_max):
    """Every standard OOBB lattice hole (m6 on 15 mm, m3 on 7.5 mm) that
    falls within the sector/beam outline, keeping a wall to each edge."""
    strip_end = _get_adjustable_strip_end(width)
    angle_beam_end = _get_angle_beam_end(width, hub_radius, angle_max)
    lattice_extent = max(
        int(max(hub_radius, angle_beam_end) / 7.5) + 2, width * 2 + 1
    )
    holes = []
    for i in range(-lattice_extent, width * 2 + 1):
        for j in range(-2, lattice_extent + 1):
            if i == 0 and j == 0:
                continue
            x = i * 7.5
            y = j * 7.5
            radius_name = "m6" if i % 2 == 0 and j % 2 == 0 else "m3"
            hole_radius = BRACKET_HOLE_RADII[radius_name]
            if (
                _fits_in_arc_sector(
                    x, y, hole_radius, hub_radius, angle_max, strip_end
                )
                or _fits_on_strip(x, y, hole_radius, strip_end)
                or _fits_on_angle_beam(
                    x, y, hole_radius, angle_max, angle_beam_end
                )
            ):
                holes.append(
                    {"pos": [x, y, 0], "rot": [0, 0, 0], "radius_name": radius_name}
                )
    return holes


def get_plate_l_angle(thing, **kwargs):
    """Build the adjustable-angle plate_l base.

    The swept fan joins the 1-unit wide strip along 0 degrees to a second
    beam on the angle side; both share the pivot's m6 hole as their first
    grid hole.  The fan circle keeps a wall past the arc (meeting the
    strip end only on the shorter parts), and the angle beam ends just
    inside the rim for the 90 degree variants or at the full strip length
    for the 180 degree ones.  A standard OOBB plate bolts over the pivot
    and locks through the arc, becoming the second leg of the L at any
    angle the arc allows: discrete holes at the increment angles or a
    continuous slot.  Every other OOBB lattice hole that lands inside the
    outline is cut so the whole part plates up like any other OOBB part.
    """
    width = kwargs.get("width", 5)
    depth = kwargs.get("depth", kwargs.get("thickness", 3))
    angle_max = kwargs.get("angle_max", 90)
    arc_style = kwargs.get("arc_style", "full_arc")
    arc_radius = kwargs.get("arc_radius", 22.5 if width == 3 else 37.5)

    radius_name = _get_arc_radius_name(arc_radius)
    slot_radius = BRACKET_HOLE_RADII[radius_name]
    hub_radius = _get_hub_radius(arc_radius, width)
    beam_center = 15 * (width - 1) / 2
    angle_beam_end = _get_angle_beam_end(width, hub_radius, angle_max)

    # Only the fan the arc needs, not a full hub disc, plus the two beams.
    # The spoke pos offset is the half-width rotated into place because the
    # pipeline applies pos after rot.
    for angle in _get_sector_spoke_angles(angle_max, hub_radius):
        angle_radians = math.radians(angle)
        oobb.append_full(
            thing,
            type="positive",
            shape="cube",
            size=[hub_radius, ADJUSTABLE_SPOKE_WIDTH, depth],
            pos=[
                ADJUSTABLE_SPOKE_WIDTH / 2 * math.sin(angle_radians),
                -ADJUSTABLE_SPOKE_WIDTH / 2 * math.cos(angle_radians),
                0,
            ],
            rot=[0, 0, angle],
        )
    theta = math.radians(angle_max)
    _append_bracket_arm(
        thing, width * 15 - 1, 15, depth, [beam_center, 0, 0], [0, 0, 0]
    )
    angle_beam_center = (angle_beam_end - 7) / 2
    _append_bracket_arm(
        thing,
        angle_beam_end + 7,
        15,
        depth,
        [
            math.cos(theta) * angle_beam_center,
            math.sin(theta) * angle_beam_center,
            0,
        ],
        [0, 0, angle_max],
    )

    if arc_style == "increment":
        arc_holes = [
            {
                "pos": [
                    round(arc_radius * math.cos(math.radians(angle)), 6),
                    round(arc_radius * math.sin(math.radians(angle)), 6),
                    0,
                ],
                "rot": [0, 0, 0],
                "radius_name": radius_name,
            }
            for angle in _get_arc_increment_angles(angle_max)
        ]
    else:
        arc_holes = [
            {"pos": position, "rot": [0, 0, 0], "radius_name": radius_name}
            for position in _get_arc_slot_positions(arc_radius, angle_max)
        ]

    # The pivot replaces the lattice hole at the origin; the arc feature is
    # authoritative, so lattice holes that crowd it are dropped.
    holes = [{"pos": [0, 0, 0], "rot": [0, 0, 0], "radius_name": "m6"}]
    holes += _filter_bracket_holes(
        _get_grid_holes_in_shape(width, hub_radius, angle_max), arc_holes
    )
    holes += arc_holes
    _append_bracket_holes(thing, holes, depth=depth)


def get_plate_bracket_l(thing, **kwargs):
    """Build a flat or folded L bracket, depending on ``bracket_style``."""
    if kwargs.get("bracket_style") == "upright":
        return get_upright_plate_bracket_l(thing, **kwargs)
    return get_flat_plate_bracket_l(thing, **kwargs)


def get_flat_plate_bracket_l(thing, **kwargs):
    """Build the angled, 3 mm flat L plate variants."""
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    angle = kwargs.get("angle", 90)
    thickness = 3
    cross_depth = 15
    first_length = width * 15 - 1
    second_length = height * 15 - 1
    shortened_second_length = second_length - 7.5
    connection_overlap = 5
    second_arm_length = shortened_second_length + connection_overlap
    radians = math.radians(angle)
    direction = [math.cos(radians), math.sin(radians), 0]
    first_hole = [0, 0, 0]
    first_hole_span = 15 * (width - 1)

    _append_bracket_arm(
        thing, first_length, cross_depth, thickness,
        [first_hole_span / 2, 0, 0], [0, 0, 0],
    )
    _append_bracket_arm(
        thing, second_arm_length, cross_depth, thickness,
        [direction[0] * (shortened_second_length / 2 - connection_overlap / 2),
         direction[1] * (shortened_second_length / 2 - connection_overlap / 2), 0],
        [0, 0, angle],
    )
    # Both standard grids start with their first hole at the shared origin.
    # The primary flange owns that shared hole and retains all of its holes.
    # The angled flange is shortened behind it so no material reaches below
    # the primary arm.  Its proximal end overlaps by the rounded-corner radius
    # so the visible connection is straight, then its holes are filtered
    # against the primary grid.
    primary_holes = _get_bracket_hole_candidates(
        width, [1, 0, 0], [0, 0, 0], first_hole, first_hole_distance=0,
    )
    angled_holes = _get_bracket_hole_candidates(
        height, direction, [0, 0, angle],
        first_hole, first_hole_distance=0,
    )
    _append_bracket_holes(
        thing, primary_holes + _filter_bracket_holes(angled_holes, primary_holes),
    )


def get_upright_plate_bracket_l(thing, **kwargs):
    """Build a solid L bracket from full-depth plates.

    The first plate always stays full length, resting face down on the
    table.  At 90 degrees the upright runs all the way down to the table
    so its hole grid is anchored to the z=0 level and the hole heights
    never move when the depth changes.  At the other angles the second
    plate is shortened like the flat variants: its lower end stays buried
    inside the shared end block so nothing pokes out past the first
    plate.
    """
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    angle = kwargs.get("angle", 90)
    thickness = kwargs.get("depth", 15)
    cross_depth = 15
    first_length = width * 15 - 1
    second_length = height * 15 - 1
    shortened_second_length = second_length - 7.5
    radians = math.radians(angle)
    direction = [math.cos(radians), 0, math.sin(radians)]
    normal = [-math.sin(radians), 0, math.cos(radians)]
    # The rising plate pivots about the centre of the shared end block.
    fold = [thickness / 2, 0, thickness / 2]

    _append_bracket_arm(
        thing, first_length, cross_depth, thickness,
        [first_length / 2, 0, 0], [0, 0, 0],
    )
    if angle == 90:
        # The upright rests on the table at z=0, flush with the first
        # plate's end.
        riser_length = second_length
        riser_center = [thickness, 0, second_length / 2]
        hole_origin = [thickness, 0, 0]
        hole_direction = [0, 0, 1]
    else:
        riser_length = shortened_second_length
        riser_center = [
            fold[0] + direction[0] * shortened_second_length / 2
            - normal[0] * thickness / 2,
            0,
            fold[2] + direction[2] * shortened_second_length / 2
            - normal[2] * thickness / 2,
        ]
        hole_origin = [
            thickness / 2 - normal[0] * thickness / 2,
            0,
            thickness / 2 - normal[2] * thickness / 2,
        ]
        hole_direction = direction
    _append_bracket_arm(
        thing, riser_length, cross_depth, thickness,
        riser_center, [0, -angle, 0],
    )
    holes = _get_upright_bracket_holes(
        width, height, angle, thickness, hole_origin, hole_direction, riser_length)
    # Avoid coincident triangulation edges at these folded angles. The 0.001 mm
    # offset retains the intended hole diameters and is below printer precision.
    affected = {3: {60, 120, 135, 150}, 5: {30, 60, 120}}
    if width == height and angle in affected.get(width, set()) and thickness == 15:
        for hole in holes:
            hole["pos"][0] += 0.001
    _append_bracket_holes(thing, holes, depth=thickness + 2 * BRACKET_HOLE_OVERHANG)


def _get_upright_bracket_holes(
        width, height, angle, thickness, hole_origin, hole_direction,
        riser_length):
    """Screw holes through both plates of an upright bracket.

    Both grids run on the regular OOBB pitch from the bottom of their
    plate.  Upright holes whose bore reaches into the first plate are
    omitted; base holes keep clear of the folded corner block and, on
    angles below 90, of the stretch the rising plate blankets.  Every
    hole overhangs the far face so it cuts clean through.
    """
    radians = math.radians(angle)
    normal = [-math.sin(radians), 0, math.cos(radians)]
    clearance = BRACKET_HOLE_EDGE_CLEARANCE + BRACKET_HOLE_RADII["m6"]
    corner_gap = thickness + clearance

    base_holes = [
        hole
        for hole in _get_bracket_hole_candidates(
            width, [1, 0, 0], [0, 0, 0], [0, 0, 0])
        if hole["pos"][0] >= corner_gap
        and _base_hole_clear(hole["pos"][0], angle, thickness)
    ]

    arm_holes = [
        hole
        for hole in _get_bracket_hole_candidates(
            height, hole_direction, [0, -angle, 0], hole_origin)
        if sum(
            (hole["pos"][i] - hole_origin[i]) * hole_direction[i]
            for i in range(3)
        ) <= riser_length - clearance
        and not _upright_hole_hits_base(
            hole["pos"], BRACKET_HOLE_RADII[hole["radius_name"]],
            angle, thickness)
    ]
    # Base holes start in air below the plate; upright holes start flush
    # on their entry face so the bottom hole cannot tail into the first
    # plate's top surface.  Both overhang the far face.
    for hole in base_holes:
        hole["pos"][2] -= BRACKET_HOLE_OVERHANG
        hole["depth"] = thickness + 2 * BRACKET_HOLE_OVERHANG
    for hole in arm_holes:
        hole["depth"] = thickness + BRACKET_HOLE_OVERHANG
    return base_holes + arm_holes


def _upright_hole_hits_base(pos, radius, angle, thickness):
    """True when an upright hole's bore reaches into the first plate.

    The bore is sampled through the plate's thickness and rejected as
    soon as its lower edge drops below the first plate's top surface
    while still over its footprint.
    """
    radians = math.radians(angle)
    normal = [-math.sin(radians), 0, math.cos(radians)]
    sin_a = math.sin(radians)
    for index in range(7):
        distance = thickness * index / 6
        x = pos[0] + normal[0] * distance
        z = pos[2] + normal[2] * distance
        if z - radius * sin_a < thickness - 1e-9 and x + radius > 0:
            return True
    return False


def _base_hole_clear(x, angle, thickness):
    """True when a rising plate at ``angle`` leaves a base hole at ``x``
    accessible."""
    if angle >= 90:
        return True
    radians = math.radians(angle)
    sin_a = math.sin(radians)
    cos_a = math.cos(radians)
    half = thickness / 2
    # Where the rising plate's upper and lower faces cross the first
    # plate's top surface.
    upper_x = half - half * sin_a + cos_a * (half - half * cos_a) / sin_a
    lower_x = half + half * sin_a + cos_a * (half + half * cos_a) / sin_a
    clearance = BRACKET_HOLE_EDGE_CLEARANCE + BRACKET_HOLE_RADII["m6"]
    return x <= upper_x - clearance or x >= lower_x + clearance


def get_hole_cover(thing, **kwargs):

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("depth", 3)                    
    rot = kwargs.get("rot", [0, 0, 0])
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")
    
    diameter = kwargs.get("diameter", 10)
    clearance = kwargs.get("clearance", 0.5)
    thickness_wall = 2
    depth_taper = 3
    depth_top = 2
    diameter_top_extra = 10
    radius_gap=6
    diameter_top_taper = 5

    #add cylinder
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = f"oobb_cylinder"    
    dep = depth - depth_taper 
    p3["depth"] = dep
    p3["radius"] = (diameter-clearance)/2
    #p3["m"] = "#"
    pos1 = copy.deepcopy(pos)         
    pos1[2] += depth_taper + dep/2
    p3["pos"] = pos1
    oobb.append_full(thing,**p3)
    
    #add cylinder taper using radius_1 and radius_2
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = f"oobb_cylinder"
    p3["depth"] = depth_taper
    p3["radius_2"] = (diameter-clearance)/2
    p3["radius_1"] = (diameter+clearance-thickness_wall)/2    
    #p3["m"] = "#"
    pos1 = copy.deepcopy(pos)
    pos1[2] += depth_taper/2
    p3["pos"] = pos1
    oobb.append_full(thing,**p3)

    #add top cylinder
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = f"oobb_cylinder"
    p3["depth"] = depth_top
    dia = diameter+diameter_top_extra
    p3["radius_2"] = (dia-diameter_top_taper)/2
    p3["radius_1"] = (dia)/2
    #p3["m"] = "#"
    pos1 = copy.deepcopy(pos)
    pos1[2] += depth-depth_top/2
    p3["pos"] = pos1
    oobb.append_full(thing,**p3)

    

    #add hole
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "negative"
    p3["shape"] = f"oobb_cylinder"
    p3["depth"] = depth - depth_top/2
    p3["radius"] = (diameter+clearance-thickness_wall)/2    

    pos1 = copy.deepcopy(pos)
    pos1[2] += depth/2 - depth_top/2
    p3["pos"] = pos1
    #p3["m"] = "#"
    oobb.append_full(thing,**p3)

    
    #diameter_top 30
    #add hole_top
    diameter_top_hole = 30
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "negative"
    p3["shape"] = f"oobb_cylinder"
    p3["depth"] = depth_top
    p3["radius"] = (diameter_top_hole)/2
    pos1 = copy.deepcopy(pos)
    pos1[2] += depth - depth_top/2

    p3["pos"] = pos1
    p3["m"] = "#"
    oobb.append_full(thing,**p3)

    pos1 = copy.deepcopy(pos)
    pos1[1] += 100



    if prepare_print:
        scad_help.prepare_base_for_print(thing, pos, **kwargs)

    
if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)
