# L plate catalogue regeneration

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/README.md) · [Part notes](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/working.yaml) · [Resolved record](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/working.yaml) · [Populated record](parts_source/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/working.yaml)

Full ID `oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth`

Input | Value
---|---
`part_name` | `plate_bracket_l`
`width` | `5` OOBB
`height` | `5` OOBB
`thickness` | `15` mm
`bracket_style` | `upright`
`fabrication.family` | `upright`
`fabrication.cut_stock` | `False`
`fabrication.assembly` | `False`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth"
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

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Measure the included angle, both arm lengths and the hole row facing each mating surface. Check the included angle and the distance from the corner to each fastener. Allow space for the driver. Check the printed mounting holes and mating parts before use.

[Layout SCAD](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/3dpr.scad) · [Layout STL](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/3dpr.stl) · [Printer project](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/working.3mf) · [Plate assignments](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/plates.yaml) · [First of 1 indexed pieces](parts/oobb_part_plate_bracket_l_5_width_5_height_15_mm_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Use one [source record](config/part_details/) per full taxonomy ID. Grid counts, thickness, angle and arc style select the geometry. See the [build setup](CATALOGUE_BUILD.md) for dependencies.

Populate validates each record before writing parts_source. The working_oomp stage creates the full ID folder and label. OpenSCAD produces each single-piece STL. The shared studio sheet supplies the indexed thumbnail. The print project retains the established P1S placement checks and can rotate long parts on the bed.

~~~powershell
python action_make_all.py --slice
python working_verify.py --require-slice --scad
python -m unittest discover -s tests
~~~

Standard L plates retain the published 5 mm corner radius. Seven upright variants have a 0.001 mm hole shift to avoid coincident edges. Check the actual mesh before changing either setting. No stock cutting or assembly is required for these individual components.
