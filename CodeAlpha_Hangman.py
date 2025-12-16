import random

words = ["python", "hangman", "developer", "college", "intellipaat"]


secret_word = random.choice(words)
guessed_letters = []  
max_attempts = 6
attempts = 0

print(" Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {max_attempts} incorrect guesses allowed.\n")


while attempts < max_attempts:
   
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())
    

    if all(letter in guessed_letters for letter in secret_word):
        print("\n Congratulations! You guessed the word correctly:", secret_word)
        break

    guess = input("\nEnter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print(" Please enter a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print(" You already guessed that letter. Try another one.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print(" Good guess!")
    else:
        attempts += 1
        print(f" Wrong guess! Attempts left: {max_attempts - attempts}")

if attempts == max_attempts:
    print("\n Game Over! You've used all your attempts.")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman! ")