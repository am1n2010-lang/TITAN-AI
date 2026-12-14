import unittest
from titan_lab.__main__ import analyze
from titan_lab.statistics import max_drawdown, daily_returns
from titan_lab.handoff import Handoff


class LabTests(unittest.TestCase):
    def test_drawdown(self):
        self.assertAlmostEqual(max_drawdown([100, 110, 88]), 20)
        self.assertIsNone(max_drawdown([100]))

    def test_returns(self):
        self.assertEqual(daily_returns([10, 10]), [0])

    def test_valid_demo(self):
        result = analyze([100, 110, 88])
        self.assertEqual(result['owner'], 'reviewer')
        self.assertEqual(result['open'], [])
        self.assertEqual(result['evidence'][-1]['largest peak-to-trough decline (%)'], 20)

    def test_invalid_demo(self):
        self.assertTrue(analyze([100, float('nan')])['open'])
        self.assertTrue(analyze([])['open'])

    def test_handoff(self):
        self.assertEqual(Handoff('1', 'validator').to('reviewer').as_dict()['owner'], 'reviewer')
