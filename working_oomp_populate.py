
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
    from working_populate import definitions
    import working_oomp_populate_extra_detail
    options = definitions(**kwargs)
    working_oomp_populate_extra_detail.main(extras=options)
    write_extras(options)


if __name__ == "__main__":
    main()
