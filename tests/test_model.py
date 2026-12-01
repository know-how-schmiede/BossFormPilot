import importlib.util
import math
from pathlib import Path
import sys
import unittest

MODEL_PATH = Path(__file__).resolve().parents[1] / 'fusion_addin/BossFormPilot/model.py'
spec = importlib.util.spec_from_file_location('bossformpilot_model_test', MODEL_PATH)
model = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = model
spec.loader.exec_module(model)


class ModelTests(unittest.TestCase):
    def test_reference_cylinder_and_blind_hole_leave_two_mm_floor(self):
        p = model.BossParameters()
        p.validate()
        self.assertEqual(p.base_diameter_mm, 10)
        self.assertEqual(p.height_mm - p.cut_depth_mm, 2)
        self.assertEqual(p.taper_radians, 0)

    def test_reference_cone_has_correct_foot_and_inward_taper(self):
        p = model.BossParameters(shape='cone')
        p.validate()
        self.assertAlmostEqual(p.base_diameter_mm, 19.237604307, places=7)
        self.assertAlmostEqual(p.taper_radians, -math.pi / 6)
        self.assertAlmostEqual(
            p.base_diameter_mm / 2 + p.height_mm * math.tan(p.taper_radians),
            p.top_diameter_mm / 2,
        )

    def test_all_supported_cone_angles_remain_wider_at_base(self):
        for angle in model.CONE_ANGLES:
            with self.subTest(angle=angle):
                p = model.BossParameters(shape='cone', angle_deg=angle)
                p.validate()
                self.assertGreater(p.base_diameter_mm, p.top_diameter_mm)

    def test_rejects_nonfinite_and_nonpositive_dimensions(self):
        for field in ('height_mm', 'top_diameter_mm', 'bore_diameter_mm'):
            for value in (0, -1, float('nan'), float('inf')):
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    model.BossParameters(**{field: value}).validate()

    def test_hole_must_leave_wall_and_blind_modes_must_leave_floor(self):
        for diameter in (10, 11):
            with self.assertRaises(ValueError):
                model.BossParameters(bore_diameter_mm=diameter).validate()
        for mode in ('blind', 'insert'):
            for depth in (0, -1, 8, 9, float('nan'), float('inf')):
                with self.subTest(mode=mode, depth=depth), self.assertRaises(ValueError):
                    model.BossParameters(bore_mode=mode, depth_mm=depth).validate()

    def test_through_boss_depth_equals_height_even_if_hidden_depth_is_invalid(self):
        p = model.BossParameters(bore_mode='through_boss', depth_mm=float('nan'))
        p.validate()
        self.assertEqual(p.cut_depth_mm, 8)

    def test_through_all_requires_target(self):
        p = model.BossParameters(bore_mode='through_all')
        with self.assertRaises(ValueError):
            p.validate()
        p.validate(has_target=True)

    def test_unit_conversion_round_trip(self):
        self.assertEqual(model.mm_to_cm(8), 0.8)
        self.assertEqual(model.cm_to_mm(0.32), 3.2)
        self.assertEqual(model.cm_to_mm(model.mm_to_cm(19.24)), 19.24)

    def test_rectangle_lines_and_shared_endpoints_give_four_positions(self):
        points = [(0, 0, 0), (10, 0, 0), (10, 0, 0), (10, 5, 0),
                  (10, 5, 0), (0, 5, 0), (0, 5, 0), (0, 0, 0)]
        self.assertEqual(model.unique_position_indices(points), [0, 1, 3, 5])

    def test_position_tolerance_preserves_distinct_close_positions(self):
        points = [(0, 0, 0), (0.000001, 0, 0), (0.00002, 0, 0)]
        self.assertEqual(model.unique_position_indices(points), [0, 2])

    def test_invalid_positions_are_not_silently_accepted(self):
        with self.assertRaises(ValueError):
            model.unique_position_indices([(float('nan'), 0, 0)])
        with self.assertRaises(ValueError):
            model.unique_position_indices([(1, 2)])

    def test_unknown_shapes_angles_and_bore_modes_are_rejected(self):
        for params in ({'shape': 'other'}, {'bore_mode': 'other'}, {'shape': 'cone', 'angle_deg': 20}):
            with self.subTest(params=params), self.assertRaises(ValueError):
                model.BossParameters(**params).validate()


if __name__ == '__main__':
    unittest.main()
