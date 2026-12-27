# Indexed angle base 10 positions, 180 degree sweep, 15 mm

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment`

Input | Value
---|---
`part_name` | `plate_l`
`width` | `10` OOBB
`height` | `1` OOBB
`thickness` | `15` mm
`arc_radius` | `37.5`
`arc_style` | `increment`
`angle_max` | `180`
`fabrication.family` | `increment`
`fabrication.cut_stock` | `False`
`fabrication.assembly` | `False`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Measure the included angle, both arm lengths and the hole row facing each mating surface. Check the printed mounting holes and mating parts before use.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

Choose one of 11 locking holes from 15° to 165° in 15° steps. The M6 pivot is at the centre of the sweep. The M3 locking position is 37.5 mm from the pivot. A mating arm and fasteners are separate.

[Source record](../../config/part_details/oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment/working.yaml) · [Build guide](../../README_AI.md) · [Indexed print](part_1/)

~~~powershell
python action_make_all.py --filter oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_increment --slice
~~~

Compare the [editable CAD](3dpr.scad), [print mesh](3dpr.stl) and [slicer report](plates.yaml). Run the full build after changing geometry to update the combined projects.

Check the printed mounting holes and mating parts before use.
