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

greeting = '''
=========================================
Welcome to Hangman: Anime Rescue Edition!
=========================================
A well-known anime character is in danger!
Guess who it is to save their legacy
before it's 'game over' for them!
'''

win_message = '''
*****************************************
Congratulations, you did it!
*****************************************
You saved this anime icon from disaster!
They're grateful for your heroic guessing
skills. The fandom can rest easy...for now!
'''

lose_message = '''
+----------------------------------------+
Oh no, we lost a GOAT!
+----------------------------------------+
The anime star couldn't escape fate...
But don't worry, their adventures await
next time. Ready to save another legend?
'''

def invalid_input() -> str:
    raise ValueError("Please enter a valid response.")

def select_random_word() -> str:
    return random.choice(WORD_BANK)

def game_lose(hangman: str, word: str) -> None:
    print(lose_message)
    print(hangman)
    print(word)

def create_blanks(word: str) -> list[str]:
    spaces = []
    for letter in word:
        if letter == " ":
            spaces.append(" ") # type: ignore
        elif letter == ".":
            spaces.append("") # type: ignore
        else:
            spaces.append("_") # type: ignore
    print(word)
    return spaces # type: ignore

def populate_blank_spaces(spaces: list[str], char: str, indicies: list[int]) -> list[str]:
    for index in indicies:
        spaces[index] = char
    print(spaces)
    return spaces

def populate_hang_man(guesses_left: int, word: str) -> None:
    if guesses_left == 6:
        print(HANGMAN_PICS[0])
    if guesses_left == 5:
        print(HANGMAN_PICS[1])
    if guesses_left == 4:
        print(HANGMAN_PICS[2])
    if guesses_left == 3:
        print(HANGMAN_PICS[3])
    if guesses_left == 2:
        print(HANGMAN_PICS[4])
    if guesses_left == 1:
        print(HANGMAN_PICS[5])
    if guesses_left == 0:
        return game_lose(HANGMAN_PICS[6], word)
    
def check_user_guess(available_chars: dict[str, bool]) -> tuple[bool, str | None]:
    user_guess = input("Guess a letter: ")
    if user_guess in available_chars and available_chars[user_guess] == False:
        print(f"{user_guess} found!")
        return True, user_guess
    return False, None
    
    
def play_hang_man():
    selected_character = select_random_word()
    available_chars = {char.lower(): False for char in selected_character if char.isalpha()}
    guesses_left = 6

    print(greeting)

    letters_guessed = create_blanks(selected_character)

    while guesses_left > 0:
        guessed_letter = ""
        char_indicies: list[int] = []

        populate_hang_man(guesses_left, selected_character)
        print("".join(letters_guessed))
        print(letters_guessed)

        valid_guess, char = check_user_guess(available_chars)
        if valid_guess == False:
            guesses_left -= 1
        else:
            if char is not None:
                guessed_letter = char
                available_chars[char] = True
                char_indicies = [i for i, c in enumerate(list(selected_character.lower())) if c == char]
                letters_guessed = populate_blank_spaces(letters_guessed, guessed_letter, char_indicies)
            else:
                return ValueError("Something is very wrong here.")
    # greeting + show empty hangman + random word selected spaces
    # ask user for letter guess
    # check letter guess against random word selected
    # if correct, fill space(s) at right index(s)
    # if incorrect, subtract guesses_left + show updated hangman
    # if user fills in all letters; game_win + current hangman state
    # is user uses up all guesses; game_lose

word = select_random_word()
play_hang_man()

# game_win()
# play_hang_man()