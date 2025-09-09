# Import The random Module
import random

# Import hangman Modules
from hangman_art import logo, stages
from hangman_words import word_list

# Generate a Random Word From The List of Words
random_word = random.choice(word_list)

# The Word in Blanks
guessed_word = "_" * len(random_word)

# Number of User's Lives
lives = 6

# The Game and Winning Statuses
game_over = False
status = ""


print(logo)
print(f"The Word is [ {random_word} ] :)")

# Loop till The Game is Over
while not game_over:
    print(f"Remaining lives: {lives}")
    print(f"Word: {" ".join(list(guessed_word))}")

    # Ask The User to Guess a Letter
    guessed_letter = input("Guess a letter: ").lower()

    # Check if The Guessed Letter is Correct
    if guessed_letter in random_word:

        # Check if The Letter Has Been Guessed Before
        if guessed_letter in guessed_word:
            print(f"[ {guessed_letter} ] Has Been Guessed Before!")

        # First Guess
        else:
            # Loop ( n ) Times, n: The Length of The Random Word
            for i in range(len(random_word)):

                # Find The Places of The Guessed Letter
                if random_word[i] == guessed_letter:
                    # Fill The Blanks
                    guessed_word = guessed_word[:i] + guessed_letter + guessed_word[i + 1:]

            # Check if The Word Has Been Completely Guessed
            if "_" not in guessed_word:
                # Change The Game and Winning Statuses
                game_over = True
                status = "You Win!"

    else:

        # Take a Life From The User
        lives -= 1

        # Show The Stage
        print(stages[lives])

        # Show Warning
        print(f"Opps! [ {guessed_letter} ] is Wrong. You Loose a Life.")

        # Check if The User Has Run Out of Lives
        if lives == 0:
            # Change The Game and Winning Statuses
            game_over = True
            status = "You Lost :("

# Show The Result to The User
print(f"Game Over: {status}")
