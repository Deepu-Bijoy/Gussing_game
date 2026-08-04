import random

LOWER = 1
UPPER = 100
MAX_ATTEMPTS = 7

secret_number = random.randint(LOWER, UPPER)

print("=== Number Guessing Game ===")
print(f"I'm thinking of a number between {LOWER} and {UPPER}.")
print(f"You have {MAX_ATTEMPTS} attempts to guess it.\n")

for attempt in range(1, MAX_ATTEMPTS + 1):
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess < secret_number:
        print("Too low!\n")
    elif guess > secret_number:
        print("Too high!\n")
    else:
        print(f" Congratulations! You guessed the number {secret_number} in {attempt} attempt(s).")
        break
else:
    print(f" Game Over! You've used all {MAX_ATTEMPTS} attempts.")
    print(f"The correct number was {secret_number}.")
