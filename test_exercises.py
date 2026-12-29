"""Run with: python3 -m unittest -v"""
import unittest
from exercises import grade, is_leap, fizzbuzz, is_prime, reverse_number

class TestExercises(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual([grade(m) for m in (90, 89, 70, 50, 49)], ["O", "A+", "A", "Pass", "Reappear"])

    def test_leap_years(self):
        self.assertTrue(is_leap(2000)); self.assertTrue(is_leap(2028))
        self.assertFalse(is_leap(1900)); self.assertFalse(is_leap(2026))

    def test_fizzbuzz(self):
        self.assertEqual(fizzbuzz(15)[-1], "FizzBuzz"); self.assertEqual(fizzbuzz(5)[2], "Fizz")

    def test_primes(self):
        self.assertEqual([n for n in range(20) if is_prime(n)], [2, 3, 5, 7, 11, 13, 17, 19])

    def test_reverse(self):
        self.assertEqual(reverse_number(1204), 4021)

if __name__ == "__main__":
    unittest.main()
