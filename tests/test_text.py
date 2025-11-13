# pylint: skip-file

import unittest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '../source'))

from source import text

class TextTest(unittest.TestCase):
	def test_italic(self) -> None:
		self.assertEqual(text.italic("text"), "\033[3mtext\033[0m")

	def test_bold(self) -> None:
		self.assertEqual(text.bold("text"), "\033[1mtext\033[0m")
		
	def test_background(self) -> None:
		self.assertEqual(text.background("text", "red"), "\033[41mtext\033[0m")
		self.assertEqual(text.background("text", "green"), "\033[42mtext\033[0m")
		self.assertEqual(text.background("text", "yellow"), "\033[43mtext\033[0m")
		self.assertEqual(text.background("text", "blue"), "\033[44mtext\033[0m")
		self.assertEqual(text.background("text", "magenta"), "\033[45mtext\033[0m")
		self.assertEqual(text.background("text", "cyan"), "\033[46mtext\033[0m")
		self.assertEqual(text.background("text", "white"), "\033[47mtext\033[0m")
		self.assertEqual(text.background("text", "default"), "\033[49mtext\033[0m")

	def test_foreground(self) -> None:
		self.assertEqual(text.foreground("text", "red"), "\033[31mtext\033[0m")
		self.assertEqual(text.foreground("text", "green"), "\033[32mtext\033[0m")
		self.assertEqual(text.foreground("text", "yellow"), "\033[33mtext\033[0m")
		self.assertEqual(text.foreground("text", "blue"), "\033[34mtext\033[0m")
		self.assertEqual(text.foreground("text", "magenta"), "\033[35mtext\033[0m")
		self.assertEqual(text.foreground("text", "cyan"), "\033[36mtext\033[0m")
		self.assertEqual(text.foreground("text", "white"), "\033[37mtext\033[0m")
		self.assertEqual(text.foreground("text", "default"), "\033[39mtext\033[0m")

	def test_format_text(self) -> None:
		self.assertEqual(text.format_text("text", "bg_red", "green", "italic", "bold"), "\x1b[41m\x1b[32m\x1b[3m\x1b[1mtext\x1b[0m")
		self.assertEqual(text.format_text("text", "default", "default", "default", "default"), "text")