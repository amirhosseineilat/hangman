from pathlib import Path
from random import choice


class Game:
    def __init__(self) -> None:
        self.data = Path("hangman.txt").read_text().split("\n")
        self.answer = choice(self.data)
        self.letters = set()
        self.status = 6

        self.memory = set()
        self.stages = [
            r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
            r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
            r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
            r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
            r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
            r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
            r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
        ]

    def run_game(self) -> None:
        print("+++ welcome to the hangman game +++")
        while True:
            self._show_hangman()
            print("used letters: ",self.memory)
            if self._win():
                print("you won")
                break
            self._create_board_answer()

    def _show_hangman(self):
        print(self.stages[self.status])

    def _get_user_input(self) -> None:
        i = input("choose a letter: ")
        if i in self.answer:
            self.letters.add(i)
        else:
            self.memory.add(i)
            self.status -= 1

        if self.status ==  0:
            print(self.stages[0])
            print("you lost")
            print(f"answer: {self.answer}")
            exit()

    def _win(self):
        for letter in self.letters:
            if (letter in self.answer
                and 
                len(self.letters) == len(self.answer)):
                return True
            return False

    def _create_base_board(self) -> str:
        board = ""
        for letter in self.answer:
            if letter in self.letters:
                board += f"{letter} "
            else:
                board += "_ "

        return board

    def _create_board_answer(self) -> None:
        board = self._create_base_board()
        print(board)
        self._get_user_input()


if __name__ == "__main__":
    Game().run_game()
