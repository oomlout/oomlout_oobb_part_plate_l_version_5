# Upright bracket 3 x 3, 120 degrees, 15 mm

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree`

Input | Value
---|---
`part_name` | `plate_bracket_l`
`width` | `3` OOBB
`height` | `3` OOBB
`thickness` | `15` mm
`angle` | `120` degrees
`bracket_style` | `upright`
`fabrication.family` | `upright`
`fabrication.cut_stock` | `False`
`fabrication.assembly` | `False`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree"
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

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Measure the included angle, both arm lengths and the hole row facing each mating surface. Check the printed mounting holes and mating parts before use.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

The second flange rises out of the base plane at 120°. The arms are 44 and 44 mm nominally. Use the supplied print orientation and check supports in the slicer.

[Source record](../../config/part_details/oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree/working.yaml) · [Build guide](../../README_AI.md) · [Indexed print](part_1/)

~~~powershell
python action_make_all.py --filter oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_120_degree --slice
~~~

Compare the [editable CAD](3dpr.scad), [print mesh](3dpr.stl) and [slicer report](plates.yaml). Run the full build after changing geometry to update the combined projects.

Check the printed mounting holes and mating parts before use.
