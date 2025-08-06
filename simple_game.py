#!/usr/bin/env python3
"""
Simple Number Guessing Game - Console Version
A Python-only version of the number guessing game that runs in the terminal.
"""

import random

def play_game():
    """Main game function"""
    print("\n🎯 Welcome to the Number Guessing Game! 🎯")
    print("=" * 50)
    print("I'm thinking of a number between 1 and 100.")
    print("You have 10 attempts to guess it correctly!")
    print("=" * 50)
    
    # Game setup
    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0
    
    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"\n📊 Attempt {attempts + 1}/{max_attempts} (Remaining: {remaining})")
        
        # Get user input
        try:
            guess = int(input("🤔 Enter your guess (1-100): "))
        except ValueError:
            print("❌ Please enter a valid number!")
            continue
        
        # Validate input
        if guess < 1 or guess > 100:
            print("⚠️ Please enter a number between 1 and 100!")
            continue
        
        attempts += 1
        
        # Check the guess
        if guess == secret_number:
            print(f"\n🎉 CONGRATULATIONS! 🎉")
            print(f"You guessed it in {attempts} attempts!")
            print(f"The number was {secret_number}")
            return True
        elif guess < secret_number:
            print("📈 Too low! Try a higher number.")
        else:
            print("📉 Too high! Try a lower number.")
    
    # Game over
    print(f"\n💥 Game Over! You've used all {max_attempts} attempts.")
    print(f"The number was {secret_number}")
    return False

def main():
    """Main program loop"""
    while True:
        won = play_game()
        
        print("\n" + "=" * 50)
        if won:
            print("🏆 You won! Great job!")
        else:
            print("😔 Better luck next time!")
        
        # Ask to play again
        while True:
            play_again = input("\n🔄 Would you like to play again? (y/n): ").lower().strip()
            if play_again in ['y', 'yes']:
                break
            elif play_again in ['n', 'no']:
                print("\n👋 Thanks for playing! Goodbye!")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")

if __name__ == "__main__":
    main()
