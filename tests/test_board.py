# pylint: skip-file

import unittest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '../source'))

from source.board import Board

class BoardTest(unittest.TestCase):
	def setUp(self) -> None:
		self.board = Board(5, 'hard')
		self.board = Board(5, 'medium')
		self.board = Board(5, 'easy')

		# Mock board for testing
		self.board._board = [
			[0, 0, 0, 0, 0],
			[0, 0, 0, 0, 0],
			[0, 0, 0, 0, 0],
			[0, 0, 0, 0, 0],
			[0, 0, 0, 0, 0]
		]

		return super().setUp()

	def test_print_board(self) -> None:
		self.assertIs(type(str(self.board)), str)

	def test_generate_board(self) -> None:
		board = self.board._generate_board()
		self.assertIs(type(board), list)
		self.assertIs(type(board[0]), list)
		self.assertIs(type(board[0][0]), int)

	def test_construct_top_row(self) -> None:
		self.assertEqual(self.board._construct_top_row(), "╔ ═ ╦ ═ ╦ ═ ╦ ═ ╦ ═ ╗")

	def test_construct_divider_row(self) -> None:
		self.assertEqual(self.board._construct_divider_row(), "╠ ═ ╬ ═ ╬ ═ ╬ ═ ╬ ═ ╣")

	def test_construct_bottom_row(self) -> None:
		self.assertEqual(self.board._construct_bottom_row(), "╚ ═ ╩ ═ ╩ ═ ╩ ═ ╩ ═ ╝")

	def test_construct_fields_row(self) -> None:
		expected_str = "╠ \x1b[32m?\x1b[0m ╬ \x1b[32m?\x1b[0m ╬ \x1b[32m?\x1b[0m ╬ \x1b[32m?\x1b[0m ╬ \x1b[32m?\x1b[0m ╣"
		self.assertEqual(self.board._construct_fields_row(0), expected_str)

		self.board._revealed_fields[0] = [True, True, True, True, True]

		self.assertEqual(self.board._construct_fields_row(0), "╠ \x1b[32m0\x1b[0m ╬ \x1b[32m0\x1b[0m ╬ \x1b[32m0\x1b[0m ╬ \x1b[32m0\x1b[0m ╬ \x1b[32m0\x1b[0m ╣")

		self.board._revealed_fields[0] = [False, False, False, False, False]

	def test_does_field_exist(self) -> None:
		self.assertTrue(self.board.does_field_exist(0, 0))
		self.assertFalse(self.board.does_field_exist(100, 100))

	def test_get_sum(self) -> None:
		self.assertEqual(self.board.get_sum(0, 0), 0)
		self.assertEqual(self.board.get_sum(4, 4), 0)

		self.board._board[0][0] = 1
		self.assertEqual(self.board.get_sum(1, 0), 1)

		self.board._board[0][0] = 0
		self.board._board[0][1] = 1
		self.board._board[1][0] = 1

		self.assertEqual(self.board.get_sum(0, 0), 2)

	def test_has_player_won(self) -> None:
		self.assertFalse(self.board.has_player_won())
		
		self.board._revealed_fields = [
			[True, True, True, True, True],
			[True, True, True, True, True],
			[True, True, True, True, True],
			[True, True, True, True, True],
			[True, True, True, True, True],
		]

		self.assertTrue(self.board.has_player_won())

	def test_enable_cheats(self) -> None:
		self.assertFalse(self.board._cheats_enabled)
		self.board.enable_cheats()
		self.assertTrue(self.board._cheats_enabled)
		self.board._cheats_enabled = False

	def test_check_field(self) -> None:
		self.assertFalse(self.board.check_field(0, 0))

		self.board._board[0][0] = 1
		self.assertTrue(self.board.check_field(0, 0))

	def test_reveal_field(self) -> None:
		self.board.reveal_field(0, 0)

		self.assertTrue(self.board._revealed_fields[0][0])

		# Nothing should happen since the field doesn't exist
		self.board.reveal_field(5, 5)

	def test_is_using_cheats(self) -> None:
		self.assertFalse(self.board.is_using_cheats())

		self.board.enable_cheats()

		self.assertTrue(self.board.is_using_cheats())