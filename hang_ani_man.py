import random


WORD_BANK = [
"Naruto Uzumaki",
"Goku",
"Monkey D. Luffy",
"Trafalgar D. Water Law",
"Monkey D. Dragon",
"Monkey D. Garp",
"Ash Ketchum",
"Eren Yeager",
"Mikasa Ackerman",
"Gojo Satoru",
"Tanjiro Kamado",
"Midoriya Izuku",
"Roronoa Zoro",
"Jotaro Kujo",
"Edward Elric",
"Kakashi Hatake",
"Levi Ackerman",
"Itachi Uchiha",
"Killua Zoldyck",
"Rem",
"Asuna Yuuki",
"Ichigo Kurosaki",
"Sakura Yamauchi"
]

HANGMAN_PICS = [
r'''
  +---+
  |   |
      |
      |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''',
r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

def invalid_input() -> str:
    raise ValueError("Please enter a valid response.")

def select_random_word() -> str:
    return random.choice(WORD_BANK)

def game_lose(hangman: str, word: str) -> None:
    print("LOSE STATE")
    print(hangman)
    print(word)

def populate_blank_spaces(word: str) -> str:
    spaces = ""
    for letter in word:
        if letter == " ":
            spaces = spaces + " "
        elif letter == ".":
            spaces = spaces + ""
        else:
            spaces = spaces + "_"
    print(word)
    return spaces

def populate_hang_man(errors_left: int, word: str) -> None:
    if errors_left == 6:
        print(HANGMAN_PICS[0])
    if errors_left == 5:
        print(HANGMAN_PICS[1])
    if errors_left == 4:
        print(HANGMAN_PICS[2])
    if errors_left == 3:
        print(HANGMAN_PICS[3])
    if errors_left == 2:
        print(HANGMAN_PICS[4])
    if errors_left == 1:
        print(HANGMAN_PICS[5])
    if errors_left == 0:
        return game_lose(HANGMAN_PICS[6], word)

# print(populate_blank_spaces(select_random_word()))
word = select_random_word()
populate_hang_man(0, word)