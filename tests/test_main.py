# pylint: skip-file

import unittest
from unittest.mock import patch
import io
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '../source'))

from source.main import main, game_setup, game_loop, validate_input, get_difficulty_multiplier

class MainTest(unittest.TestCase):
	@patch('sys.stdout', new_callable=io.StringIO)
	@patch('builtins.input', side_effect=['2', '_', '_', '3'])
	def test_main(self, _, mock_out) -> None:
		main()

		output = mock_out.getvalue()
		self.assertIn("Welcome to Abandoned Space Station!", output)
		self.assertIn("1. Play game", output)
		self.assertIn("2. View leaderboard", output)
		self.assertIn("3. Quit game", output)
		self.assertIn("Invalid input! Please enter '1', '2' or '3.", output)
		self.assertIn("Quitting game...", output)

	@patch('sys.stdout', new_callable=io.StringIO)
	@patch('builtins.input', side_effect=['1', '5', '5'])
	def test_main_game_setup(self, _, mock_out) -> None:
		main(True)

		output = mock_out.getvalue()

		self.assertIn("Reached game_setup", output)

	@patch('sys.stdout', new_callable=io.StringIO)
	@patch('builtins.input', side_effect=['1', '5', 'invalid_input', 'easy', 'q', '1'])
	def test_game_setup(self, _, mock_out) -> None:
		with self.assertRaises(SystemExit):
			game_setup()

		output = mock_out.getvalue()
		self.assertIn("Invalid input! Please enter a number greater than 4.", output)
		self.assertIn("Invalid input! Please enter 'easy', 'medium' or 'hard'.", output)
		self.assertIn("Enter the coordinates of the field you want to flip.", output)
		self.assertIn("Quitting game...", output)

	@patch('sys.stdout', new_callable=io.StringIO)
	# Inputs in order: invalid, invalid, invalid, invalid, correct, correct, cheat code, correct, correct
	@patch('builtins.input', side_effect=['', '1', '22', 'AA', 'A1', 'A2', 'uuddlrlrba', 'A1', '_', 'A1'])
	def test_game_loop(self, _, mock_output) -> None:
		game_loop(5, 'testing', 1)

		output = mock_output.getvalue()

		# Cursed test to check if we do have a 5x5 board
		self.assertIn("    1   2   3   4   5\n  ╔ ═ ╦ ═ ╦ ═ ╦ ═ ╦ ═ ╗", output)
		self.assertIn("Enter the coordinates of the field you want to flip.", output)
		self.assertIn("Invalid input! Please enter a valid coordinate.", output)
		# Check if the first field has been revealed
		self.assertIn("╠ \x1b[32m0\x1b[0m ╬", output)

		game_loop(5, 'testing', 2)

		mock_output.seek(0)
		output = mock_output.getvalue()

		self.assertIn("Game over! You hit a mine.", output)

		game_loop(5, 'testing', 3)

		mock_output.seek(0)
		output = mock_output.getvalue()

		self.assertIn("Congratulations! You have revealed all fields.", output)

	def test_konami_code(self) -> None:
		self.assertEqual(validate_input("uuddlrlrba", [[]]), 1115141139)

	def test_get_difficulty_multiplier(self) -> None:
		self.assertEqual(get_difficulty_multiplier("easy"), 1)
		self.assertEqual(get_difficulty_multiplier("medium"), 2)
		self.assertEqual(get_difficulty_multiplier("hard"), 3)
		self.assertEqual(get_difficulty_multiplier("invalid"), 1)
