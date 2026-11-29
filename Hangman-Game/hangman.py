import random
words = ["python", "coding", "script", "laptop", "screen"]
word = random.choice(words)
guess_letters = ""
attempts = 6

print("Welcome to Hangman Game")
print("HINT: This is a term related to computers or programming.")
while attempts > 0:
    display_word = ""

    for letter in word:
        if letter in guess_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:", attempts)

    if "_" not in display_word:
        print("Congratulations! You won")
        break
    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter")
        continue

    if guess in guess_letters:
        print("You already guessed this letter")
        continue

    if guess in word:
        print("Correct guess")
        guess_letters += guess
    else:
        print("Wrong guess..!")
        guess_letters += guess
        attempts -= 1

if attempts == 0:
    print("\nGame Over")
    print("The correct word was:", word)