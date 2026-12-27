# L plates and brackets

Each [source record](config/part_details/) describes one independently printable component. Width and height use the OOBB grid. Thickness and locking radius use millimetres. Match the folder ID to the taxonomy when adding a variant. The adjustable bases accept a separate mating arm. These files supply the base alone.

## Build from the project root

Use Python 3.12 with OOBB, OOMP and Roboclick importable. Install OpenSCAD and Blender on PATH or set OPENSCAD_EXE and BLENDER_EXE. Bambu Studio is required for slicing. Set BAMBU_STUDIO_EXE if needed.

~~~powershell
python -m pip install -r requirements-catalogue.txt
python action_make_all.py --filter oobb_part_plate_bracket_l_3_width_3_height_15_mm_depth_135_degree --slice
python action_make_all.py --slice
python working_verify.py --require-slice --scad
python -m unittest discover -s tests
~~~

Make-all always populates the selected records and materialises them with working_oomp. It exports binary STL via OpenSCAD, builds studio images, writes printer projects and publishes the indexed pieces, README pairs and navigation. The optional --slice flag requires a warning-free result. Matching archive hashes retain previous slice results. Use the full build after changing geometry to regenerate the combined 3MFs. Filtered commands leave the combined files untouched.

Run `python action_generate_readmes.py` to refresh the Markdown, thumbnails and navigation for existing files. Run `python catalogue.py verify` to check linked pages and render provenance. The independent verifier also checks part identities, the two print scopes, actual mesh and placement data, and optionally recompiles the portable SCAD from each piece folder.

## Geometry and presentation

Standard L plates use the original 5 mm corner radius. The angle bases use an M6 pivot and M3 locking circle, inset 15 degrees from either end. A 90 degree sweep allows locking from 15 to 75 degrees. A 180 degree sweep allows 15 to 165 degrees. The indexed versions use 15 degree steps. The slot versions connect the positions along the arc.

The export stage checks every mesh for a single closed body. Some OpenSCAD builds leave a pair of zero-area triangles on the five-position 180 degree bases. The exporter removes only zero-area faces and checks that every remaining triangle, the bounds and volume are unchanged. The indexed STL is the production mesh.

The studio uses the [OOBB style](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/RENDER_STYLE.md). The full sheet shows angled and top views. Its first panel supplies both PNG thumbnails. Each taxonomy leaf carries the identical production STL beside the full ID and README. Unqualified right-angle records share a prefix with some angled designs and use the _part leaf.

## Storage and Git history

The initial refresh was explicitly authorised to replace history after verification.
Verified worktree archives, hash manifests and original Git bundles are retained
outside this checkout under `C:/gh/_repository_recovery/catalogue_refresh_2026-11-14/`.
They preserve old navigation-only material and uncommitted work. Ignored build and
dependency caches are local and excluded from the published tree.

Normal future updates use ordinary commits. Do not reset history on each build.
Any future reset must preserve current files, all relevant refs, dirty/index changes
and remote-only work, then validate the final tree. Create a parentless commit from
that reviewed tree and publish only with an explicit old-remote-SHA lease. Verify an
independent full clone before expiring old local reflogs or collecting objects.
Do not claim GitHub server storage is reclaimed simply because its branch changed.

[Refresh record](MAINTENANCE.md)

## Editable P1S printer files

Install the printer-project dependencies with
`python -m pip install -r components/print_profiles/requirements.txt`.
After producing the STL files, run `python working_3mf.py --slice`, then run
`python catalogue.py docs` and `python catalogue.py verify`.

The repository collection is under `output/main/` and individual designs are
beside each STL in `parts/<full-part-id>/`. Each directory has a `plates.yaml` with
the source STL hashes, named plates and Bambu Studio results. Open the numbered
3MF that contains the desired plate in Bambu Studio. The normal catalogue build
regenerates the printer files after mesh export. Oversized rectangular footprints are rotated on the bed when necessary; exclusion areas are checked against the actual projected geometry. Seven angled brackets use a 0.001 mm hole-position offset to avoid coincident mesh edges while retaining their hole diameters.

[Shared OOBB workflow](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/AGENTS.md)
