"""This module provides functions for formatting text using ANSI escape codes."""

COLORS = {
  "black": "0",
  "red": "1",
  "green": "2",
  "yellow": "3",
  "blue": "4",
  "magenta": "5",
  "cyan": "6",
  "white": "7",
  "default": "9"
}

def italic(text: str) -> str:
	"""Formats the given text in italic using ANSI escape codes.

	Args:
		text (str): The text to format

	Returns:
		str: The formatted text
	"""

	text = text.replace('\033[0m', '')
	return f"\033[3m{text}\033[0m"

def bold(text: str) -> str:
	"""Formats the given text in bold using ANSI escape codes.

	Args:
		text (str): The text to format

	Returns:
		str: The formatted text
	"""

	text = text.replace('\033[0m', '')
	return f"\033[1m{text}\033[0m"

def background(text: str, color: str) -> str:
	"""Adds a background color to the given text using ANSI escape codes.

	Args:
		text (str): The text to format
		color (str): The color to use for the background

	Returns:
		str: The formatted text
	"""

	text = text.replace('\033[0m', '')
	return f"\033[4{COLORS[color]}m{text}\033[0m"

def foreground(text: str, color: str) -> str:
	"""Adds a foreground color to the given text using ANSI escape codes.

	Args:
		text (str): The text to format
		color (str): The color to use for the foreground

	Returns:
		str: The formatted text
	"""

	text = text.replace('\033[0m', '')
	return f"\033[3{COLORS[color]}m{text}\033[0m"

def format_text(text: object, *args: str) -> str:
	"""Formats the given text using the specified formatting options.

	Args:
		text (object): The text to format
		*args (str): The formatting options to apply

	Returns:
		str: The formatted text
	"""

	_bold = False
	_italic = False
	_foreground_color = "default"
	_background_color = "default"

	text = str(text)

	for arg in args:
		if arg == "bold":
			_bold = True
		elif arg == "italic":
			_italic = True
		elif arg in COLORS:
			_foreground_color = arg
		elif arg.startswith("bg_") and arg[3:] in COLORS:
			_background_color = arg[3:]

	if _bold:
		text = bold(text)

	if _italic:
		text = italic(text)

	if _foreground_color != "default":
		text = foreground(text, _foreground_color)

	if _background_color != "default":
		text = background(text, _background_color)

	return text
