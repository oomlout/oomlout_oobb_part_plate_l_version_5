"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth"


ASSETS = ROOT / "showcase/models"


def arrange(**kwargs):
    bench(214,-15)
    mesh(ASSETS/"base.stl","dark",(0,0,-6))
    mesh(ASSETS/"upright.stl","yellow",(-37.5,0,37.5),(0,-90,0))
    for y in (-15,15):
        mesh(PART/"3dpr.stl",pos=(-37.5,y,0))
        for c in (37.5,67.5):
            hardware("bolt30",(c-37.5,y,15))
            hardware("nut6",(c-37.5,y,-11.2))
            hardware("bolt30",(-22.5,y,c),(0,90,0))
            hardware("nut6",(-43.5,y,c),(0,-90,0))
    camera(205,(-4,0,31),(1.46,-1.07,.84))
