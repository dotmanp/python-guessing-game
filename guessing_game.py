secret_word = ("giraffe", "tiger", "lion", "dog")
guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False

while guess not in secret_word and guess_count < guess_limit:
    guess = input("Enter your guess: ")
    guess_count += 1
if guess not in secret_word:
    out_of_guesses = True
if guess in secret_word and not out_of_guesses:
    print("YOU WIN!")
else:
    print("Out of Guesses, YOU LOSE!")