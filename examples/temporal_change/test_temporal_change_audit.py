import unittest
from temporal_change_audit import audit, demo


class TemporalAuditTests(unittest.TestCase):
    def test_demo(self):
        result = demo()
        self.assertEqual(result['counts'], dict(stable_background=1, stable_foreground=1, gained=1, lost=1, excluded=1, unknown=1))
        self.assertEqual(result['comparable_cells'], 4)
        self.assertEqual((result['gained_m2'], result['lost_m2'], result['net_m2']), (4, 4, 0))
        self.assertAlmostEqual(result['coverage_fraction'], 2/3)

    def test_no_comparable_cells(self):
        result = audit([[None]], [[1]], [[True]], 1)
        self.assertIsNone(result['net_m2'])
        self.assertEqual(result['coverage_fraction'], 0)

    def test_malformed_grid(self):
        with self.assertRaises(ValueError):
            audit([[0, 1]], [[1]], [[True, True]], 1)

    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            audit([[0]], [[1]], [[True]], float('nan'))

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            audit([[2]], [[1]], [[True]], 1)


if __name__ == '__main__':
    unittest.main()
