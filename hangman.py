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


	def _create_board_answer(self):
		i = input()
		if i in self.answer:
			self.letters.add(i)

		for letter in self.answer:

			if letter in self.letters:
				self.board += f"{letter} "
			else:
				self.board += f"_ "
				
		print(self.board)
		self.board = ""


Game().run_game()