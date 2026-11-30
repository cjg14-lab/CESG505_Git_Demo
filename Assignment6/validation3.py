"""
Validation of the PlateElement class (Assignment 6).

HOW TO run this test (from the Assignment6 folder):
    python -m unittest -v validation3.py
    (use "py" instead of "python" if that is what works on your machine)

examples.csv has one test case per line, 20 comma-separated numbers:
    X1x,X1y, X2x,X2y, X3x,X3y, E, nu,
    U1x,U1y, U2x,U2y, U3x,U3y,
    F1x,F1y, F2x,F2y, F3x,F3y
"""

import csv
import unittest

import numpy as np

from plateelement import PlateElement


class TestPlateElement(unittest.TestCase):

    def setUp(self):
        # read and organize the test cases: one dictionary per line of examples.csv
        self.tests = []
        with open('examples.csv', 'r') as f:
            for row in csv.reader(f):
                if len(row) == 0:        # skip blank lines
                    continue
                v = [float(x) for x in row]
                self.tests.append({
                    'X1': np.array(v[0:2]),
                    'X2': np.array(v[2:4]),
                    'X3': np.array(v[4:6]),
                    'params': {'E': v[6], 'nu': v[7]},
                    'U1': np.array(v[8:10]),
                    'U2': np.array(v[10:12]),
                    'U3': np.array(v[12:14]),
                    'F1': np.array(v[14:16]),
                    'F2': np.array(v[16:18]),
                    'F3': np.array(v[18:20]),
                })

    def make_element(self, case):
        """build the element for one example and apply its displacements"""
        elem = PlateElement(case['X1'], case['X2'], case['X3'], case['params'])
        elem.setDisp(case['U1'], case['U2'], case['U3'])
        return elem

    def check_force(self, name):
        """compare getF1/getF2/getF3 against the expected values for every example"""
        self.assertGreater(len(self.tests), 0, "no test cases were read from examples.csv")
        for i, case in enumerate(self.tests, start=1):
            with self.subTest(example=i):
                elem = self.make_element(case)
                actual = getattr(elem, 'get' + name)()
                np.testing.assert_allclose(actual, case[name], rtol=1e-8, atol=1e-12,
                                           err_msg="{} wrong in example {}".format(name, i))

    def test_F1(self):
        self.check_force('F1')

    def test_F2(self):
        self.check_force('F2')

    def test_F3(self):
        self.check_force('F3')


if __name__ == '__main__':
    unittest.main(argv=['ignored'], exit=False, verbosity=2)
