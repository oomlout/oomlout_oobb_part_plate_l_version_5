import math
import unittest

import working_scad


class BracketHoleClearanceTests(unittest.TestCase):
    def test_holes_with_less_than_three_mm_edge_clearance_are_excluded(self):
        holes = [
            {"pos": [0, 0, 0], "rot": [0, 0, 0], "radius_name": "m6"},
            {"pos": [9.49, 0, 0], "rot": [0, 0, 0], "radius_name": "m6"},
            {"pos": [9.50, 0, 0], "rot": [0, 0, 0], "radius_name": "m6"},
        ]

        accepted = working_scad._filter_bracket_holes(holes[1:], [holes[0]])

        self.assertEqual([holes[2]], accepted)

    def test_accepted_bracket_holes_always_have_three_mm_edge_clearance(self):
        angle = 30
        direction = [math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0]
        primary = working_scad._get_bracket_hole_candidates(
            3, [1, 0, 0], [0, 0, 0], [0, 0, 0], first_hole_distance=0,
        )
        angled = working_scad._get_bracket_hole_candidates(
            3, direction, [0, 0, angle],
            [0, 0, 0], first_hole_distance=0,
        )

        accepted = working_scad._filter_bracket_holes(angled, primary)

        for hole in accepted:
            for other in primary:
                required_distance = (
                    working_scad.BRACKET_HOLE_RADII[hole["radius_name"]]
                    + working_scad.BRACKET_HOLE_RADII[other["radius_name"]]
                    + working_scad.BRACKET_HOLE_EDGE_CLEARANCE
                )
                self.assertGreaterEqual(math.dist(hole["pos"], other["pos"]), required_distance)

    def test_flat_primary_flange_holes_are_never_removed_for_an_angle(self):
        angle = 30
        direction = [math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0]
        primary = working_scad._get_bracket_hole_candidates(
            3, [1, 0, 0], [0, 0, 0], [0, 0, 0], first_hole_distance=0,
        )
        angled = working_scad._get_bracket_hole_candidates(
            3, direction, [0, 0, angle], [0, 0, 0], first_hole_distance=0,
        )

        accepted = primary + working_scad._filter_bracket_holes(angled, primary)

        self.assertEqual(primary, accepted[:len(primary)])
        self.assertLess(len(accepted), len(primary) + len(angled))

    def test_flat_flange_hole_grids_share_a_zero_zero_first_hole(self):
        angle = 45
        direction = [math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0]

        primary = working_scad._get_bracket_hole_candidates(
            3, [1, 0, 0], [0, 0, 0], [0, 0, 0], first_hole_distance=0,
        )
        angled = working_scad._get_bracket_hole_candidates(
            3, direction, [0, 0, angle], [0, 0, 0], first_hole_distance=0,
        )

        self.assertEqual([0, 0, 0], primary[0]["pos"])
        self.assertEqual([0, 0, 0], angled[0]["pos"])


class AdjustableAngleArcTests(unittest.TestCase):
    def test_arc_radius_name_follows_the_oobb_grid(self):
        self.assertEqual("m6", working_scad._get_arc_radius_name(30))
        self.assertEqual("m3", working_scad._get_arc_radius_name(37.5))
        self.assertEqual("m3", working_scad._get_arc_radius_name(22.5))

    def test_increment_angles_step_fifteen_and_stop_short_of_the_max(self):
        self.assertEqual(
            [15, 30, 45, 60, 75], working_scad._get_arc_increment_angles(90)
        )
        self.assertEqual(
            [15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165],
            working_scad._get_arc_increment_angles(180),
        )

    def test_slot_spans_fifteen_to_fifteen_short_in_one_mm_steps(self):
        positions = working_scad._get_arc_slot_positions(37.5, 180)

        self.assertAlmostEqual(
            37.5 * math.cos(math.radians(15)), positions[0][0], places=3
        )
        self.assertAlmostEqual(
            37.5 * math.sin(math.radians(15)), positions[0][1], places=3
        )
        self.assertAlmostEqual(
            -37.5 * math.cos(math.radians(15)), positions[-1][0], places=3
        )
        self.assertAlmostEqual(
            37.5 * math.sin(math.radians(15)), positions[-1][1], places=3
        )
        gaps = [math.dist(a, b) for a, b in zip(positions, positions[1:])]
        self.assertLessEqual(max(gaps), 1.05)

    def test_arc_features_stay_inside_the_hub_wall(self):
        for arc_radius, width in ((22.5, 3), (37.5, 5)):
            radius_name = working_scad._get_arc_radius_name(arc_radius)
            slot_radius = working_scad.BRACKET_HOLE_RADII[radius_name]
            hub_radius = working_scad._get_hub_radius(arc_radius, width)

            positions = working_scad._get_arc_slot_positions(arc_radius, 180)
            positions += [
                [
                    arc_radius * math.cos(math.radians(angle)),
                    arc_radius * math.sin(math.radians(angle)),
                    0,
                ]
                for angle in working_scad._get_arc_increment_angles(180)
            ]
            for position in positions:
                distance = math.hypot(position[0], position[1])
                self.assertLessEqual(distance + slot_radius, hub_radius)

    def test_hub_circle_stays_arc_sized(self):
        self.assertEqual(27.3, working_scad._get_hub_radius(22.5, 3))
        for width in range(4, 11):
            self.assertEqual(42.3, working_scad._get_hub_radius(37.5, width))


class AdjustableSectorShapeTests(unittest.TestCase):
    def test_spokes_span_the_sweep_and_overlap_to_the_rim(self):
        for hub_radius in (27.3, 42.3):
            for angle_max in (90, 180):
                angles = working_scad._get_sector_spoke_angles(angle_max, hub_radius)

                self.assertEqual(0, angles[0])
                self.assertEqual(angle_max, angles[-1])
                steps = [b - a for a, b in zip(angles, angles[1:])]
                for step in steps:
                    gap_at_rim = math.radians(step) * hub_radius
                    self.assertLess(gap_at_rim, working_scad.ADJUSTABLE_SPOKE_WIDTH)

    def test_grid_holes_stay_off_the_exposed_edges(self):
        holes = working_scad._get_grid_holes_in_shape(5, 42.3, 90)
        found = {
            (round(hole["pos"][0], 3), round(hole["pos"][1], 3)): hole["radius_name"]
            for hole in holes
        }

        self.assertNotIn((0, 0), found)
        self.assertEqual("m6", found[(15, 0)])
        self.assertEqual("m3", found[(7.5, 0)])
        self.assertEqual("m6", found[(15, 15)])
        self.assertEqual("m6", found[(0, 15)])
        self.assertEqual("m3", found[(0, 7.5)])
        self.assertNotIn((-7.5, 7.5), found)
        self.assertNotIn((0, -7.5), found)
        for (x, y), _ in found.items():
            self.assertEqual(0, (x * 2) % 15)
            self.assertEqual(0, (y * 2) % 15)

    def test_angle_beam_carries_the_hole_grid(self):
        hub = working_scad._get_hub_radius(37.5, 5)
        # The 90 degree beam stops just inside the fan rim, so it carries
        # holes only up to the arc.
        holes = working_scad._get_grid_holes_in_shape(5, hub, 90)
        found = {
            (round(hole["pos"][0], 3), round(hole["pos"][1], 3)): hole["radius_name"]
            for hole in holes
        }

        for k in range(1, 5):
            self.assertEqual(
                "m6" if k % 2 == 0 else "m3", found[(0, k * 7.5)]
            )
        self.assertNotIn((0, 37.5), found)
        self.assertNotIn((0, 45), found)

        # The 180 degree beam runs the full strip length.
        holes = working_scad._get_grid_holes_in_shape(5, hub, 180)
        found = {
            (round(hole["pos"][0], 3), round(hole["pos"][1], 3)): hole["radius_name"]
            for hole in holes
        }

        for k in range(1, 9):
            self.assertEqual(
                "m6" if k % 2 == 0 else "m3", found[(-k * 7.5, 0)]
            )
        self.assertNotIn((-67.5, 0), found)

    def test_angle_beam_top_is_concealed_by_the_hub_circle(self):
        for arc_radius, width in ((22.5, 3), (37.5, 5)):
            hub = working_scad._get_hub_radius(arc_radius, width)
            beam_end = working_scad._get_angle_beam_end(width, hub, 90)
            # The arm's r5 rounded corners reach slightly past its end face.
            corner_reach = math.hypot(2.5, beam_end - 5) + 5
            self.assertLessEqual(corner_reach, hub)

    def test_grid_holes_fill_the_half_disc_and_beam_for_180(self):
        holes = working_scad._get_grid_holes_in_shape(5, 42.3, 180)
        found = {
            (round(hole["pos"][0], 3), round(hole["pos"][1], 3)): hole["radius_name"]
            for hole in holes
        }

        self.assertIn((-15, 15), found)
        self.assertIn((0, 15), found)
        self.assertEqual("m6", found[(-15, 0)])
        self.assertEqual("m3", found[(-7.5, 0)])
        self.assertNotIn((-7.5, -7.5), found)

    def test_grid_holes_keep_clearance_to_the_arc_feature(self):
        grid = working_scad._get_grid_holes_in_shape(5, 42.3, 180)
        arc = [
            {"pos": pos, "rot": [0, 0, 0], "radius_name": "m3"}
            for pos in working_scad._get_arc_slot_positions(37.5, 180)
        ]

        accepted = working_scad._filter_bracket_holes(grid, arc)

        for hole in accepted:
            for feature in arc:
                separation = math.dist(hole["pos"], feature["pos"])
                required = (
                    working_scad.BRACKET_HOLE_RADII[hole["radius_name"]]
                    + working_scad.BRACKET_HOLE_RADII[feature["radius_name"]]
                    + working_scad.BRACKET_HOLE_EDGE_CLEARANCE
                )
                self.assertGreaterEqual(separation, required)


if __name__ == "__main__":
    unittest.main()
