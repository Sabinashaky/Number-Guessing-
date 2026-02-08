secret_number = 7

guess = int(input("Guess the number (1 to 10): "))

if guess == secret_number:
    print("Congratulations! You guessed it right")
else:
    print("Sorry! Wrong guess")
