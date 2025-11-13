# pylint: skip-file

import unittest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '../source'))

from source import util

class UtilTest(unittest.TestCase):
	def test_convert_to_number(self) -> None:
		self.assertEqual(util.convert_to_number("5"), 5)
		self.assertEqual(util.convert_to_number("5.5"), 5.5)
		self.assertEqual(util.convert_to_number("5,5"), 5.5)
		self.assertEqual(util.convert_to_number("5.5.5"), None)
		self.assertEqual(util.convert_to_number("5,5,5"), None)
		self.assertEqual(util.convert_to_number("nsdadan"), None)

	def test_check_console_window_dimensions(self) -> None:
		self.assertTrue(util.check_console_window_dimensions(8, 8))
		self.assertFalse(util.check_console_window_dimensions(100000, 100000))

	def test_center_text(self) -> None:
		# Not really able to test this since the console window width and height will differ
		self.assertIn("text", util.center_text("text"))