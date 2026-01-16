# Number-Guessing-Game-Python

Author: Babyface Mokoena
Language: Python

## Description

The Number Guessing Game is a simple Python program where the computer randomly selects a number between 1 and 100, and the user tries to guess it. The program provides feedback if the user's guess is too high or too low. The game continues until the user guesses the correct number or reaches the maximum number of attempts. It is designed to demonstrate basic Python programming concepts such as loops, conditional statements, user input, and the random module.

## Features

Generates a random number between 1 and 100

User can make multiple guesses

Provides feedback: "Too high" or "Too low"

Limits the number of attempts

Beginner-friendly and easy to understand

## Project Structure
number-guessing-game/
├── guessing_game.py
└── README.md

## How to Run

Ensure Python 3 is installed on your system.

Navigate to the project directory.

Run the program using:

python guessing_game.py

## Usage

The program will prompt the user to guess the number.

After each guess, it will indicate whether the guess is too high or too low.

The user wins if they guess the correct number within the allowed attempts.

The game ends automatically if the maximum number of attempts is reached.

## Example:

Welcome to the Number Guessing Game!
I have selected a number between 1 and 100.
You have 5 attempts to guess it.

Enter your guess: 50
Too low!
Attempts remaining: 4

Enter your guess: 75
Too high!
Attempts remaining: 3

Enter your guess: 68
🎉 Congratulations! You guessed the number in 3 attempts.

## Error Handling

The program expects numeric input.

If a non-numeric value is entered, the program may display an error message. (Can be enhanced with input validation.)

## Technologies Used

Python 3

Random number generation (random module)

Loops and conditional statements

User input handling


## License

This project is open-source and free to use for educational purposes.
