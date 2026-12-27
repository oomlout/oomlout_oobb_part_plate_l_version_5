"""Check plate definitions, the published corner radii and the repaired arc exports."""
from collections import Counter
from pathlib import Path
import tempfile
import unittest

import trimesh
import yaml
from working_populate import ROOT, definitions, definition


class PlateTests(unittest.TestCase):
    def test_catalogue_coverage(self):
        rows = definitions()
        counts = Counter(row["fabrication"]["family"] for row in rows)
        self.assertEqual(counts, dict(standard=74, flat=12, upright=18, increment=32, full_arc=32))
        for row in rows:
            if row["fabrication"]["family"] == "standard":
                self.assertEqual(row["oobb_details"]["corner_radius"], 5)
            piece, = row["oobb_details"]["printed_pieces"]
            self.assertEqual((piece["slot"], piece["quantity"], piece["index"]), (1, 1, 1))

    def test_invalid_sweep_or_taxonomy(self):
        source = next((ROOT/"config/part_details").glob("*_3_width_1_height_*_full_arc/working.yaml"))
        original = yaml.safe_load(source.read_bytes())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / source.parent.name / "working.yaml"
            path.parent.mkdir()
            for key, value in (("angle_max", 120), ("arc_radius", 37.5), ("taxonomy_7", "broken"),
                               ("thickness", True), ("printed_pieces", [])):
                with self.subTest(key=key):
                    path.write_text(yaml.safe_dump(dict(original, **{key:value})), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        definition(path)
        with self.assertRaises(ValueError):
            definitions(filter="no_such_id")

    def test_adjustable_exports_have_one_closed_body(self):
        paths = list((ROOT/"parts").glob("*_5_width_1_height_*_180_degree_max_*/3dpr.stl"))
        self.assertEqual(len(paths), 4)
        for path in paths:
            mesh = trimesh.load_mesh(path)
            self.assertTrue(mesh.is_volume)
            self.assertEqual(mesh.body_count, 1)
            self.assertTrue((mesh.area_faces > 0).all())
