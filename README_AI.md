# L plate catalogue regeneration

Use one [source record](config/part_details/) per full taxonomy ID. Grid counts, thickness, angle and arc style select the geometry. See the [build setup](CATALOGUE_BUILD.md) for dependencies.

Populate validates each record before writing parts_source. The working_oomp stage creates the full ID folder and label. OpenSCAD produces each single-piece STL. The shared studio sheet supplies the indexed thumbnail. The print project retains the established P1S placement checks and can rotate long parts on the bed.

~~~powershell
python action_make_all.py --slice
python working_verify.py --require-slice --scad
python -m unittest discover -s tests
~~~

Standard L plates retain the published 5 mm corner radius. Seven upright variants have a 0.001 mm hole shift to avoid coincident edges. Check the actual mesh before changing either setting. No stock cutting or assembly is required for these individual components.
