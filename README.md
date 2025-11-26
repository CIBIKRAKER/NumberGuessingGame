# Number Generator Game

A simple Python game where the player tries to guess the number randomly chosen by the computer. The game includes multiple difficulty levels and provides feedback on wins and losses.

---

## Features

* Random number generation between 1 and 50.
* Three difficulty levels:

  * **Easy**: 10 attempts
  * **Medium**: 5 attempts
  * **Hard**: 3 attempts
* Win/Lose notifications.
* Repeats after each round.

---

## Installation

1. Make sure you have **Python 3.x** installed.
2. Download or clone this repository.
3. Navigate to the project folder.

---

## Usage

Run the game using the command:

```bash
python filename.py
```

Replace `filename.py` with the actual file name.

### How to Play

1. After running, the game will welcome you and display a number range.
2. Choose a difficulty level:

   * Type `1` for Easy (10 attempts)
   * Type `2` for Medium (5 attempts)
   * Type `3` for Hard (3 attempts)
3. Input your guess for the number.
4. The game will tell you if your guess matches the computer's number.
5. If you guess correctly, you win!
6. If you run out of attempts, the game will show a "Better luck next time" message.
7. After each round, the game restarts and you can play again.

---

## Example

```
Welcome to the Number Generator!
I'm thinking of a number between 1 and 50.

Please select a difficulty level:
1. Easy (10 attempts)
2. Medium (5 attempts)
3. Hard (3 attempts)

Choose a difficulty (1, 2, or 3): 1
1. Guess the number: 1
Your number 1
My guess: 1
-------------------------------------
You won!
```

---

## Notes

* If an invalid difficulty is chosen, the game defaults to Easy with 10 attempts.
* The number is randomly generated each time you guess, so it may change between attempts.

---


