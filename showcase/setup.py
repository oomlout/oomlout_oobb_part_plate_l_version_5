"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth"


def arrange(**kwargs):
    bench(210)
    mesh(PART/"3dpr.stl",pos=(-37,0,74),rot=(180,0,0))
    box("Shelf board","oak",(0,0,79),(98,57,10),1)
    box("Upright","oak",(-43,0,37),(12,57,74),1)
    camera(199,(0,0,40),(1.45,-1.06,.58))
