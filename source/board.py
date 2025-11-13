"""This module contains the Board class, which is responsible for generating and managing the game board."""

import random
from text import format_text

class Board:
	"""The Board class is responsible for generating and managing the game board."""

	def __init__(self, fields: int, difficulty: str, testing_mode: int = 0) -> None:
		self._fields = fields
		self._difficulty = difficulty
		self._board = self._generate_board()
		self._revealed_fields = [[False for _ in range(fields)] for _ in range(fields)]
		self._cheats_enabled = False

		# Testing override so we can be sure the testing field is always the same
		if testing_mode == 1:
			self._board[0][0] = 0
			self._board[0][1] = 0

		if testing_mode == 2:
			self._board[0][0] = 1
			self._board[0][1] = 1

		if testing_mode == 3:
			self._revealed_fields = [[True for _ in range(fields)] for _ in range(fields)]

	def __str__(self) -> str:
		return self._construct_board_string()

	def _generate_board(self) -> list[list[int]]:
		"""Generates a new board list with mines placed on it.

		Returns:
			list[list[int]]: The generated board.
		"""

		mine_count = 0

		if self._difficulty == "easy":
			mine_count = self._fields
		elif self._difficulty == "medium":
			mine_count = int(self._fields * 1.75) # Why are we unable to use floor or ceil functions again
		elif self._difficulty == "hard":
			mine_count = int(self._fields * 2.25)

		board: list[list[int]] = []

		for _ in range(self._fields):
			board_row: list[int] = []

			for _ in range(self._fields):
				board_row.append(0)

			board.append(board_row)

		for _ in range(mine_count):
			row = random.randint(0, self._fields - 1)
			col = random.randint(0, self._fields - 1)

			while board[row][col] == 1:
				row = random.randint(0, self._fields - 1)
				col = random.randint(0, self._fields - 1)

			board[row][col] = 1

		return board

	def _construct_column_nums(self) -> str:
		"""Constructs the column numbers for the board.

		Returns:
			str: The column numbers for the board.
		"""

		# Some cursed formatting that is hardcoded, but who cares
		nums = "    1"

		for i in range(2, self._fields + 1):
			nums += f"   {i}" if i < 10 else f"  {i}"

		return nums


	def get_sum(self, row: int, index: int) -> int:
		"""Calculates the sum for a given field on the board based on the adjacent fields.

		Args:
			row (int): The row of the field.
			index (int): The index of the field.

		Returns:
			int: The sum of the adjacent fields.
		"""

		# NOTE: This is a *very* naive implementation. Could probably be improved on.
		adjacent_sum = 0

		if row > 0:
			adjacent_sum += self._board[row - 1][index]

		if row < len(self._board) - 1:
			adjacent_sum += self._board[row + 1][index]

		if index > 0:
			adjacent_sum += self._board[row][index - 1]

		if index < len(self._board[0]) - 1:
			adjacent_sum += self._board[row][index + 1]

		if row > 0 and index > 0:
			adjacent_sum += self._board[row - 1][index - 1]

		if row < len(self._board) - 1 and index < len(self._board[0]) - 1:
			adjacent_sum += self._board[row + 1][index + 1]

		if row > 0 and index < len(self._board[0]) - 1:
			adjacent_sum += self._board[row - 1][index + 1]

		if row < len(self._board) - 1 and index > 0:
			adjacent_sum += self._board[row + 1][index - 1]

		return adjacent_sum


	def _construct_top_row(self) -> str:
		"""Generates the top row of the board.

		Returns:
			str: The top row of the board.
		"""

		return f"╔ ═ {"╦ ═ " * (self._fields - 1)}╗"


	def _construct_fields_row(self, row: int) -> str:
		"""Constructs a row of fields for the board.

		Args:
			row (int): The row of the board.

		Returns:
			str: A row of fields for the board, formatted as a string.
		"""

		board_row = self._board[row]
		revealed_fields_row = self._revealed_fields[row]

		if revealed_fields_row[0]:
			line_0_text = format_text(self.get_sum(row, 0), "red" if self._cheats_enabled and board_row[0] == 1 else "green")
		else:
			line_0_text = format_text("?", "red" if self._cheats_enabled and board_row[0] == 1 else "green")

		line = f"╠ {line_0_text}"

		for i, _ in enumerate(board_row[1:]):
			if revealed_fields_row[i + 1]:
				line += f" ╬ {format_text(self.get_sum(row, i + 1), "red" if self._cheats_enabled and board_row[i + 1] == 1 else "green")}"
			else:
				line += f" ╬ {format_text("?", "red" if self._cheats_enabled and board_row[i + 1] == 1 else "green")}"

		return f"{line} ╣"


	def _construct_divider_row(self) -> str:
		"""Constructs a divider row for the board.

		Returns:
			str: A divider row for the board.
		"""

		return f"╠ ═ {"╬ ═ " * (self._fields - 1)}╣"


	def _construct_bottom_row(self) -> str:
		"""Constructs the bottom row of the board.

		Returns:
			str: The bottom row of the board.
		"""

		return f"╚ ═ {"╩ ═ " * (self._fields - 1)}╝"


	def _construct_board_string(self) -> str:
		"""Constructs the board as a string.

		Returns:
			str: The board as a string.
		"""

		# Topmost row is not the board but the numbers for the coordinates
		column_nums = self._construct_column_nums()
		top_row = self._construct_top_row()
		top_fields_row = self._construct_fields_row(0)

		board_str = f"{column_nums}\n  {top_row}\nA {top_fields_row}"

		for i, _ in enumerate(self._board[1:]):
			row_letter = chr(65 + i + 1)
			divider_row = f"  {self._construct_divider_row()}"
			fields_row = f"{row_letter} {self._construct_fields_row(i + 1)}"

			board_str += f"\n{divider_row}\n{fields_row}"

		board_str += f"\n  {self._construct_bottom_row()}"

		return board_str

	def enable_cheats(self) -> None:
		"""Enables cheats for the board. This will show the location of all mines on the board."""

		self._cheats_enabled = True

	def check_field(self, row: int, index: int) -> bool:
		"""Checks a field on the board.

		Args:
			row (int): The row of the field.
			index (int): The index of the field.

		Returns:
			bool: Whether the field contained a mine.
		"""

		self._revealed_fields[row][index] = True
		return self._board[row][index] == 1

	def reveal_field(self, row: int, index: int) -> None:
		"""Reveals a field on the board.

		Args:
			row (int): The column of the field.
			index (int): The row of the field.
		"""

		try:
			self._revealed_fields[row][index] = True
		except IndexError:
			pass

	def does_field_exist(self, row: int, index: int) -> bool:
		"""Checks if a field exists on the board.

		Args:
			row (int): The column of the field.
			index (int): The row of the field.

		Returns:
			bool: Whether the field exists.
		"""

		try:
			# pylint: disable=pointless-statement
			# Disabling the warning because we're just checking if the field exists
			self._board[row][index]
			return True
		except IndexError:
			return False

	def has_player_won(self) -> bool:
		"""Checks if there are any remaining fields to reveal.

		Returns:
			bool: Whether there are any remaining fields to reveal
		"""
		for i, row in enumerate(self._board):
			for j, _ in enumerate(row):
				if self._board[i][j] == 0 and not self._revealed_fields[i][j]:
					return False

		return True

	def is_using_cheats(self) -> bool:
		"""Checks if the board is using cheats.

		Returns:
			bool: Whether the board is using cheats.
		"""

		return self._cheats_enabled
