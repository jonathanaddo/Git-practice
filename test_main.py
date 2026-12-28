
import unittest

from main import (
    calculate_electrical_power,
    calculate_mechanical_output_power
)


class TestPowerCalculations(unittest.TestCase):

    def test_electrical_power(self):
        result = calculate_electrical_power(220, 10)
        self.assertEqual(result, 2200)

    def test_mechanical_output_power(self):
        result = calculate_mechanical_output_power(2200, 0.85)
        self.assertEqual(result, 1870.0)


if __name__ == "__main__":
    unittest.main()
