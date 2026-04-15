import random
from hangman_art import stages, logo
from hangman_words import word_list


name = input("Hello, what is your name? ")

lives = 6
print(logo)
print(f"Welcome to Hangman's Game ****{name}****, You have {lives} lives to use. Enjoy the game!")


chosen_word = random.choice(word_list)

position = ""
word_len = len(chosen_word)
for i in range(word_len):
    position += "_"
print("Word to guess: " + position)


game_over = False
right_guess = []

while not game_over:

    print(f"You have {lives}/6 LIVES LEFT ")
    guess = input("Guess a letter: ").lower()

    if guess in right_guess:
        print(f"Hello '{guess}' is already used. Guess a different letter")

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            right_guess.append(guess)
        elif letter in right_guess:
            display += letter
        else:
            display += "_"

    print("Word to guess: " + display)

    if guess not in chosen_word:
        print(f"You guessed '{guess}', that's not in the word. You lose a life.")
        lives -= 1

        if lives == 0:
            game_over = True

            print(f"Sorry {name}! , the correct guess was {chosen_word}, YOU LOSE!")

    if "_" not in display:
        game_over = True
        print("Great job, YOU WIN ")


while not game_over:
    guess = input("Guess a letter: ").lower()

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            right_guess.append(guess)
        elif letter in right_guess:
            display += letter
        else:
            display += " _ "
    print(display)
    
    if guess not in chosen_word:
        lives -= 1
        if lives == 0:
            game_over = True
            print(f"Game Over {name}! You loose!!")

    if "_" not in display:
        game_over = True
        print(f"You win {name}. Well done.")


    print(stages[lives])
print("Bye")
