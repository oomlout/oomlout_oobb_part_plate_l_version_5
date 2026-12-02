"""Regression checks for printable layouts and closed folded brackets."""
from pathlib import Path
import unittest
import numpy as np
import trimesh
from working_3mf import arrange, printer_limits, ROOT

class PrintGeometryTests(unittest.TestCase):
    def test_previous_nonmanifold_brackets_are_closed(self):
        variants = [(3,60),(3,120),(3,135),(3,150),(5,30),(5,60),(5,120)]
        for size, angle in variants:
            identity = f'oobb_part_plate_bracket_l_{size}_width_{size}_height_15_mm_depth_{angle}_degree'
            with self.subTest(part=identity):
                mesh = trimesh.load_mesh(ROOT/'parts'/identity/'3dpr.stl')
                self.assertTrue(mesh.is_volume)
                self.assertEqual(mesh.body_count, 1)

    def test_long_plate_can_fit_diagonally(self):
        path = ROOT/'parts/oobb_part_plate_l_10_width_1_height_15_mm_depth_180_degree_max_full_arc/3dpr.stl'
        mesh = trimesh.load_mesh(path)
        limits = printer_limits(ROOT/'source_file/print_profiles/default.3mf')
        with self.assertRaises(ValueError):
            arrange([('plate', mesh)], *limits)
        mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi/4,[0,0,1]))
        self.assertEqual(len(arrange([('plate', mesh)], *limits)), 1)
