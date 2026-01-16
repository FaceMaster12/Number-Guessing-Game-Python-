import random

# Game variables and initialization
winningNumber = random.randint(1, 100)
maxAttempts = 6
attemptCount = 0


# welcome message

print(" Hi there! Welcome to the Guessing Game by Babyface Mokoena.")
print("You have", maxAttempts, "attempts to guess a number between 1 and 100.")

# Main game loop
while attemptCount < maxAttempts:
    userNum= int(input("Enter  the namber you guess: "))
    attemptCount += 1   

    if userNum < winningNumber:
        print("Too low")
    elif userNum > winningNumber:
        print("Too high")

    else:
        print("Congratulations! you have guessed the correct number", winningNumber, "in", attemptCount, "attempts.")
        break
else:
    print("Sorry, You have run out of attempts. The correct number was", winningNumber, "Good Bye")
    

