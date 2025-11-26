

import random


def main():
    while True:
        print("Welcome to the Number Generator!")
        print("I'm thinking of a number between 1 and 50.")
        
        print("\nPlease select a difficulty level:")
        print("1. Easy (10 attempts)")
        print("2. Medium (5 attempts)")
        print("3. Hard (3 attempts)")

        attempts = 0

        difficulty = input("\nChoose a difficulty (1, 2, or 3): ")
    
        if difficulty == '1':
            attempts = 10

        elif difficulty == '2':
            attempts = 5
            
        elif difficulty == '3':
            attempts = 3
            
        else:
            print("Invalid choice. Defaulting to Easy level with 10 attempts.")
            attempts = 10
            
        for i in range(attempts):
                guessNumber = random.randrange(1,2)

                guess = int(input(f"{i + 1}. Guess the number: "))
                if guess == guessNumber:
                    print(f"Your number {guess}")
                    print(f"My guess: {guessNumber}")
                    print("-------------------------------------")
                    print("You won!\n")
                    break
                else:
                    print(f"Your number {guess}")
                    print(f"My guess: {guessNumber}")
                    continue
        else:
            print("\n-------------------------------------")
            print("Better luck next time!")
        print("-------------------------------------\n")
        
    

if __name__ == "__main__":
    main()