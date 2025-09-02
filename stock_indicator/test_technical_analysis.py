import unittest
import pandas as pd
from technical_analysis import calculate_sma, calculate_rsi, calculate_macd

class TestTechnicalAnalysis(unittest.TestCase):
    """
    Unit tests for the technical analysis functions.
    """

    def setUp(self):
        """
        Set up the test data.
        """
        self.data = pd.DataFrame({
            "Close": [10, 12, 15, 11, 13, 16, 18, 20, 19, 22, 25, 23, 21, 24, 27, 30, 28, 26, 29, 32]
        })

    def test_calculate_sma(self):
        """
        Test the calculate_sma function.
        """
        sma_10 = calculate_sma(self.data, 10)
        self.assertAlmostEqual(sma_10.iloc[-1], 26.5, places=2)
        self.assertEqual(len(sma_10), 20)

    def test_calculate_rsi(self):
        """
        Test the calculate_rsi function.
        """
        rsi_14 = calculate_rsi(self.data)
        self.assertAlmostEqual(rsi_14.iloc[-1], 73.53, places=2)
        self.assertEqual(len(rsi_14), 20)

    def test_calculate_macd(self):
        """
        Test the calculate_macd function.
        """
        macd_line, signal_line, histogram = calculate_macd(self.data)
        self.assertAlmostEqual(macd_line.iloc[-1], 4.729, places=3)
        self.assertAlmostEqual(signal_line.iloc[-1], 3.907, places=3)
        self.assertAlmostEqual(histogram.iloc[-1], 0.822, places=3)
        self.assertEqual(len(macd_line), 20)
        self.assertEqual(len(signal_line), 20)
        self.assertEqual(len(histogram), 20)

if __name__ == '__main__':
    unittest.main()
