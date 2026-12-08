from pathlib import Path

class Game:
	def __init__(self):
		data = Path('hangman.txt').read_text().split('\n')


Game()