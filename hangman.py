from pathlib import Path
from random import choice

class Game:
	def __init__(self):
		self.data = Path('hangman.txt').read_text().split('\n')
		self.answer = choice(self.data)
		self.letters = set()
		self.board = ""

	def run_game(self):
		while True:

			self._create_board_answer()

	def _get_user_input(self):
		i = input()
		if i in self.answer:
			self.letters.add(i)

	def _create_base_board(self):
		for letter in self.answer:

			if letter in self.letters:
				self.board += f"{letter} "
			else:
				self.board += f"_ "

	def _create_board_answer(self):
		self._get_user_input()
		self._create_base_board()
		print(self.board)
		self.board = ""




Game().run_game()