# 🎮 Hangman Game

A simple command-line implementation of the classic **Hangman** word-guessing game, built with Python and Object-Oriented Programming (OOP).

## 📌 About

Hangman is a word-guessing game where the player tries to discover a hidden word by guessing its letters one at a time.

The game randomly selects a word from a predefined word list. The player must guess the letters before running out of attempts.

Each incorrect guess brings the hangman closer to completion!

## ✨ Features

- Random word selection from an external text file.
- ASCII art visualization of the hangman.
- Tracks correctly guessed letters using a Python `set`.
- Dynamically generates the word board.
- Object-oriented code structure using a `Game` class.
- Reads word data using Python's `pathlib` module.

## 📂 Project Structure

```text
hangman/
│
├── hangman.py      # Main game implementation
├── hangman.txt     # Word list
└── README.md       # Project documentation
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/amirhosseineilat/hangman.git
```

### 2. Navigate to the project directory

```bash
cd hangman
```

### 3. Run the game

Make sure Python 3 is installed, then execute:

```bash
python hangman.py
```

## 🎯 How to Play

1. Run the game.
2. A random word will be selected.
3. The hidden word will appear as underscores (`_`).
4. Enter a letter to guess.
5. Correct guesses reveal the matching letters.
6. Incorrect guesses update the hangman's drawing.
7. The game ends when you run out of attempts.

## 🛠️ Technologies Used

- **Python 3**
- `pathlib` – File handling and reading the word list.
- `random` – Random word selection.
- `set` – Tracking guessed letters.

## 📚 Concepts Practiced

This project was built as a Python practice project, focusing on:

- Object-Oriented Programming (OOP)
- Classes and instance attributes
- Encapsulation and methods
- Sets and strings
- File handling
- Random selection
- Loops and conditional statements

## 👨‍💻 Author

**Amirhossein Eilat**

GitHub: [@amirhosseineilat](https://github.com/amirhosseineilat)

---

⭐ If you find this project interesting, feel free to explore the code!