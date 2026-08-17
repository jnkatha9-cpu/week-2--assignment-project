# Import the random library
import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Ask the user to choose a difficulty
difficulty = input("Choose difficulty (Easy, Medium, Hard): ").lower()

# Set the number of attempts based on difficulty
if difficulty == "easy":
    attempts = 10
elif difficulty == "medium":
    attempts = 7
elif difficulty == "hard":
    attempts = 5
else:
    print("Invalid difficulty. Please choose Easy, Medium, or Hard.")
    exit()

print(f"You have {attempts} guesses.")

# Keep asking the user while attempts are left
while attempts > 0:

    # Ask the user to guess the number
    guess = int(input("Guess the number between 1 and 100: "))

    # Reduce the number of attempts
    attempts -= 1

    # Compare the guess with the random number
    if guess == random_number:
        print("Correct! You got it!")
        break

    elif guess > random_number:
        print("Too high!")

    else:
        print("Too low!")

    # Display remaining guesses
    print(f"You have {attempts} guesses remaining.")

# If the player uses all attempts
if attempts == 0 and guess != random_number:
    print(f"Game over! The number was {random_number}.")





