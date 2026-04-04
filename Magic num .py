import random

magic_number = random.randint(1, 10)

while True:
    guess = int(input("Guess the magic number (1-10): "))

    if guess == 4:
        print("Correct! You win!")
        break
    else:
        print("Try again!")
