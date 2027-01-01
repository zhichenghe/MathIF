import unittest

from prime_math import compute_score
from prime_math.grader import math_equal


class AnswerGroupingTest(unittest.TestCase):
    def test_parentheses_change_precedence(self):
        self.assertFalse(math_equal("(1+2)*3", "1+2*3"))
        self.assertFalse(math_equal("1/(2+3)", "1/2+3"))

    def test_fraction_arguments_stay_separate(self):
        self.assertFalse(compute_score(r"\boxed{\frac{1}{23}}", r"\frac{12}{3}")[0])

    def test_boxed_answer_goes_through_the_same_check(self):
        self.assertFalse(compute_score(r"\boxed{2*(3+4)}", "2*3+4")[0])
        self.assertTrue(compute_score(r"\boxed{2*(3+4)}", "14")[0])

    def test_optional_outer_delimiters(self):
        self.assertTrue(math_equal("(1, 2)", "1, 2"))
        self.assertTrue(math_equal("[1, 2]", "1, 2"))
        self.assertTrue(math_equal("{3}", "3"))

    def test_interval_endpoints(self):
        self.assertTrue(math_equal("Interval.open(1,2)", "(1,2)"))
        self.assertFalse(math_equal("(1,2)", "[1,2]"))


if __name__ == "__main__":
    unittest.main()
