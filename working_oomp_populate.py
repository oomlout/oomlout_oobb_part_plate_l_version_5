
import copy

from oomp_populate_helper import build_oomp_id, write_extras


def apply_plate_details(option):
    """Add the shared OOMP and OOBB metadata for an L plate or bracket."""
    width = option["width"]
    height = option["height"]
    thickness = option["thickness"]
    part_name = option.get("part_name", "plate_l")
    angle = option.get("angle")
    angle_max = option.get("angle_max")
    arc_style = option.get("arc_style")

    description_main = f"{width}_width_{height}_height_{thickness}_mm_depth"
    if angle is not None:
        description_main += f"_{angle}_degree"
    if angle_max is not None:
        description_main += f"_{angle_max}_degree_max_{arc_style}"

    option["classification"] = "oobb"
    option["type"] = "part"
    option["size"] = part_name
    option["name"] = part_name
    option["color"] = ""
    option["description_main"] = description_main
    option["description_extra"] = ""
    option["manufacturer"] = ""
    option["part_number"] = ""
    option["taxonomy_1"] = "oobb"
    option["taxonomy_2"] = "part"
    option["taxonomy_3"] = part_name
    option["taxonomy_4"] = f"{width}_width"
    option["taxonomy_5"] = f"{height}_height"
    option["taxonomy_6"] = f"{thickness}_mm_depth"
    option["oobb_details"] = {
        "oobb_name": part_name,
        "width": width,
        "height": height,
        "depth": thickness,
        "thickness": thickness,
    }
    if angle is not None:
        option["taxonomy_7"] = f"{angle}_degree"
        option["oobb_details"]["angle"] = angle
    if angle_max is not None:
        option["taxonomy_7"] = f"{angle_max}_degree_max"
        option["taxonomy_8"] = arc_style
        option["oobb_details"]["angle_max"] = angle_max
        option["oobb_details"]["arc_style"] = arc_style
        option["oobb_details"]["arc_radius"] = option["arc_radius"]
    if "bracket_style" in option:
        option["oobb_details"]["bracket_style"] = option["bracket_style"]


def main(**kwargs):
    options = []

    # The two initial 15 mm versions are folded brackets.  Their 3 mm
    # counterparts remain the established flat plate_l family.
    for thickness in (3, 15):
        for width in range(3, 11):
            for height in range(3, width + 1):
                option = {"width": width, "height": height, "thickness": thickness}
                if thickness == 15 and (width, height) in ((3, 3), (5, 5)):
                    option["part_name"] = "plate_bracket_l"
                    option["bracket_style"] = "upright"
                options.append(option)
        #add equal numbered ones 12 to 15
        for side in range(12, 16):
            option = {"width": side, "height": side, "thickness": thickness}
            if thickness == 15:
                option["part_name"] = "plate_bracket_l"
                option["bracket_style"] = "upright"
            options.append(option)

    # The flat family stays plate_l.  Only the folded 15 mm family is named
    # plate_bracket_l.
    for width, height in ((3, 3), (5, 5)):
        for thickness in (3, 15):
            bracket_style = "upright" if thickness == 15 else "flat"
            for angle in (30, 45, 60, 120, 135, 150):
                options.append(
                    {
                        "width": width,
                        "height": height,
                        "thickness": thickness,
                        "part_name": "plate_bracket_l" if thickness == 15 else "plate_l",
                        "bracket_style": bracket_style,
                        "angle": angle,
                    }
                )

    # Adjustable-angle bases: a 1-unit wide strip with a pivot hub and an
    # arc, so a standard plate can be bolted on at a chosen angle.  The
    # locking radius sits further out on the longer strips; the 3 length
    # locks through its m3 holes at 22.5.
    for length in range(3, 11):
        arc_radius = 22.5 if length == 3 else 37.5
        for thickness in (3, 15):
            for angle_max in (90, 180):
                for arc_style in ("increment", "full_arc"):
                    options.append(
                        {
                            "width": length,
                            "height": 1,
                            "thickness": thickness,
                            "angle_max": angle_max,
                            "arc_style": arc_style,
                            "arc_radius": arc_radius,
                        }
                    )

    for option in options:
        apply_plate_details(option)

    extras = [copy.deepcopy(option) for option in options]

    import working_oomp_populate_extra_detail

    working_oomp_populate_extra_detail.main(extras=extras)
    write_extras(extras)


if __name__ == "__main__":
    main()
