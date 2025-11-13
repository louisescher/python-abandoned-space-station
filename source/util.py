"""Utility functions for the game."""

import os

def convert_to_number(text: str) -> int | float | None:
	"""Try to convert a given string into a number.
	
	Automatically detects if the string contains a comma or a dot
	and converts to floats instead of integers accordingly.
	
	Args:
		input (str): The input string

	Returns:
		int | float: The converted number
	"""

	if "," in text:
		text = text.replace(",", ".")

	if "." in text:
		try:
			formatted = float(text)
			return formatted
		except ValueError:
			return None
	else:
		try:
			formatted = int(text)
			return formatted
		except ValueError:
			return None

def check_console_window_dimensions(board_width: int, board_height: int) -> bool:
	"""Check if the console window is big enough for the given board dimensions.

	Args:
		board_width (int): The total width of the board
		board_height (int): The total height of the board

	Returns:
		bool: Whether the console window is big enough
	"""

	terminal_width = os.get_terminal_size().columns
	terminal_height = os.get_terminal_size().lines

	return terminal_width > board_width and terminal_height > board_height

def center_text(input_str: str) -> str:
	"""Center a given text in the terminal window.

	Args:
		text (str): The text to center

	Returns:
		str: The centered text
	"""

	terminal_width = os.get_terminal_size().columns
	terminal_height = os.get_terminal_size().lines

	string = ""

	for _ in range((terminal_height // 2) - 1):
		string += "\n"

	string += f"{input_str:^{terminal_width}}"

	for _ in range((terminal_height // 2) - 1):
		string += "\n"

	return string
