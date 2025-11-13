"""The main module of the game. Contains the main function and the game loop."""

import os
import sys
import util
import text
from board import Board

def print_instructions() -> None:
	"""Prints the instructions for the game."""

	print("Enter the coordinates of the field you want to flip.")
	print("You can press 'q' to quit the game.")

def validate_input(player_input: str, board: Board) -> bool | int:
	"""Validates the player input.

	Args:
		player_input (str): The player input
		board (Board): The game board

	Returns:
		bool | int: _description_
	"""

	# ;)
	if player_input.lower() == "uuddlrlrba":
		return 1115141139

	if player_input.lower() == "q":
		print("Quitting game...")
		sys.exit()

	if len(player_input) < 2:
		print("Invalid input! Please enter a letter and a number.")
		return False

	try:
		row = ord(player_input[0].upper()) - 65
		index = int(player_input[1]) - 1

		if not board.does_field_exist(row, index):
			print("Invalid input! Please enter a valid coordinate.")
			return False
	except ValueError:
		print("Invalid input! Please enter a valid coordinate.")
		return False

	return True

def get_difficulty_multiplier(difficulty: str) -> int:
	"""Returns the difficulty multiplier.

	Args:
		difficulty (str): The difficulty

	Returns:
		int: The difficulty multiplier
	"""
	if difficulty == "easy":
		return 1

	if difficulty == "medium":
		return 2

	if difficulty == "hard":
		return 3

	return 1

def game_loop(fields: int, difficulty: str, testing_mode: int = 0) -> tuple[int, bool]:
	"""The main game loop. Handles the game logic.

	Args:
		fields (int): The amount of fields
		difficulty (str): The difficulty

	Returns:
		int: The player's score
	"""

	board = Board(fields, difficulty, testing_mode)

	display_width = (fields * 4) + 1
	display_height = 0

	is_running = True

	score = 0
	difficulty_multiplier = get_difficulty_multiplier(difficulty)

	loops = 0

	while is_running:
		os.system('cls' if os.name == 'nt' else 'clear')

		if not util.check_console_window_dimensions(display_width, display_height) and testing_mode == 0: # pragma: no cover
			# Not testing this since it's a terminal check, and the terminal size will differ
			print(util.center_text("Terminal too small! Please resize."))
			input("Press any key to continue...")

		print(board)

		print_instructions()

		valid_input = False

		while not valid_input:
			player_input = input("Enter your move: ")
			result = validate_input(player_input, board)

			if result == 1115141139:
				board.enable_cheats()
				valid_input = True
			else:
				valid_input = bool(result)

		if player_input != "uuddlrlrba":
			(row, index) = (ord(player_input[0].upper()) - 65, int(player_input[1]) - 1)

			if board.check_field(row, index) is True:
				print("Game over! You hit a mine.")
				input("Press any key to continue...")

				is_running = False
				break

			score += 1 * difficulty_multiplier + board.get_sum(row, index)

			# This should never fail since we validated the input
			board.reveal_field(row, index)

		has_revealed_all_fields = board.has_player_won()

		if has_revealed_all_fields:
			print("Congratulations! You have revealed all fields.")
			is_running = False
			break

		if testing_mode > 0 and loops >= 1:
			break

		loops += 1

	return (score, board.is_using_cheats())

def save_score(name: str, score: int) -> None: # pragma: no cover
	# Not testing this since it involves writing to disk
	"""Saves the player's score to the leaderboard.

	Args:
		name (str): The player's name
		score (int): The player's score
	"""

	file_path = os.path.join(os.path.dirname(__file__), "../leaderboard.csv")

	with open(file_path, "a", encoding="utf-8") as file:
		file.write(f"{name},{score}\n")

	print("Score saved!")


def game_setup(testing: bool = False) -> None:
	"""A setup function for the game. Asks the player for the board size and difficulty.

	Returns:
		tuple[int, str]: The board size and difficulty
	"""
	fields = None
	difficulty = None

	if testing:
		print("Reached game_setup")
		return

	while not fields or fields < 5:
		fields = util.convert_to_number(input("Enter the size of the board (5+): "))
		if not fields or fields < 5:
			print("Invalid input! Please enter a number greater than 4.")

	while not difficulty or difficulty not in ["easy", "medium", "hard"]:
		difficulty = input("Enter the difficulty (easy, medium, hard): ")
		if not difficulty or difficulty not in ["easy", "medium", "hard"]:
			print("Invalid input! Please enter 'easy', 'medium' or 'hard'.")

	(score, using_cheats) = game_loop(int(fields), difficulty)

	if not using_cheats: # pragma: no cover
		# Not testing this since it involves writing to disk
		name = None

		while not name or len(name) < 3:
			name = input("Enter your name (3+ characters): ")
			if not name or len(name) < 3:
				print("Invalid input! Please enter a name with 3 or more characters.")

		save_score(name, score)


def print_leaderboard() -> None: # pragma: no cover
	# This is not covered since we can't guarantee the file will exist, the contents will be the same, etc.
	"""Prints the leaderboard."""

	file_path = os.path.join(os.path.dirname(__file__), "../leaderboard.csv")

	print(text.bold("Leaderboard"))

	if not os.path.exists(file_path):
		print("No scores found.")
		return

	with open(file_path, "r", encoding="utf-8") as file:
		scores = file.readlines()

	if not scores:
		print("No scores found.")
		return

	parsed_scores: list[tuple[str, int]] = []

	for score in scores:
		(name, points) = score.strip().split(",")
		parsed_scores.append((name, int(points)))

	parsed_scores.sort(key = lambda row: row[1], reverse = True)

	print("Leaderboard:")

	for i, parsed_score in enumerate(parsed_scores):
		print(f"{i + 1}. {parsed_score[0]}: {parsed_score[1]} points")


def main(testing: bool = False) -> None:
	"""The main function of the game."""

	is_running = True

	while is_running:
		os.system('cls' if os.name == 'nt' else 'clear')
		print("Welcome to Abandoned Space Station!")
		print("1. Play game")
		print("2. View leaderboard")
		print("3. Quit game")

		choice = None

		while not choice or choice not in ["1", "2", "3"]:
			choice = input("Enter your choice: ")
			if not choice or choice not in ["1", "2", "3"]:
				print("Invalid input! Please enter '1', '2' or '3.")

		if choice == "1":
			game_setup(testing)
		elif choice == "2":
			print_leaderboard()

			print("Press any key to continue...")
			input()
		elif choice == "3":
			print("Quitting game...")
			is_running = False

		if testing:
			break

if __name__ == "__main__": # pragma: no cover
	# Not testing this since it can only be tested by running the script itself
	main()
