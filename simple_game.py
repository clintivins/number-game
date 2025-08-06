#!/usr/bin/env python3
"""
Simple Number Guessing Game - Console Version
A Python-only version of the number guessing game that runs in the terminal.
Enhanced with difficulty levels and scoring system.
"""

import random
import time

def choose_difficulty():
    """Let player choose difficulty level"""
    print("\n🎯 Choose Your Difficulty Level:")
    print("=" * 40)
    print("1. 🟢 Easy   - Numbers 1-50  (8 attempts)")
    print("2. 🟡 Normal - Numbers 1-100 (10 attempts)")
    print("3. 🔴 Hard   - Numbers 1-500 (15 attempts)")
    print("=" * 40)
    
    while True:
        try:
            choice = int(input("Enter your choice (1-3): "))
            if choice == 1:
                return {"name": "Easy", "max_num": 50, "attempts": 8}
            elif choice == 2:
                return {"name": "Normal", "max_num": 100, "attempts": 10}
            elif choice == 3:
                return {"name": "Hard", "max_num": 500, "attempts": 15}
            else:
                print("⚠️ Please enter 1, 2, or 3!")
        except ValueError:
            print("⚠️ Please enter a valid number!")

def calculate_score(attempts, max_attempts, difficulty_multiplier):
    """Calculate score based on performance"""
    if attempts <= max_attempts:
        base_score = (max_attempts - attempts + 1) * 100
        return int(base_score * difficulty_multiplier)
    return 0

def play_game():
    """Main game function with enhanced features"""
    # Choose difficulty
    difficulty = choose_difficulty()
    
    print(f"\n🎯 Welcome to the Number Guessing Game! 🎯")
    print("=" * 50)
    print(f"🎚️ Difficulty: {difficulty['name']}")
    print(f"🎲 I'm thinking of a number between 1 and {difficulty['max_num']}.")
    print(f"🎯 You have {difficulty['attempts']} attempts to guess it correctly!")
    print("=" * 50)
    
    # Game setup
    secret_number = random.randint(1, difficulty['max_num'])
    max_attempts = difficulty['attempts']
    attempts = 0
    start_time = time.time()
    
    # Difficulty scoring multiplier
    multiplier = {"Easy": 1.0, "Normal": 1.5, "Hard": 2.0}[difficulty['name']]
    
    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"\n📊 Attempt {attempts + 1}/{max_attempts} (Remaining: {remaining})")
        
        # Get user input
        try:
            guess = int(input(f"🤔 Enter your guess (1-{difficulty['max_num']}): "))
        except ValueError:
            print("❌ Please enter a valid number!")
            continue
        
        # Validate input
        if guess < 1 or guess > difficulty['max_num']:
            print(f"⚠️ Please enter a number between 1 and {difficulty['max_num']}!")
            continue
        
        attempts += 1
        
        # Check the guess
        if guess == secret_number:
            end_time = time.time()
            time_taken = round(end_time - start_time, 1)
            score = calculate_score(attempts, max_attempts, multiplier)
            
            print(f"\n🎉 CONGRATULATIONS! 🎉")
            print(f"✅ You guessed it in {attempts} attempts!")
            print(f"⏱️ Time taken: {time_taken} seconds")
            print(f"🏆 Score: {score} points")
            print(f"🎲 The number was {secret_number}")
            return True, score, attempts, time_taken
        elif guess < secret_number:
            # Enhanced hints for too low
            difference = secret_number - guess
            if difference > 100:
                print("📈 WAY TOO LOW! 🔥 You're freezing cold! Try MUCH higher.")
            elif difference > 50:
                print("📈 Too low! 🥶 Getting warmer, but try much higher.")
            elif difference > 20:
                print("📈 Too low! 🌡️ You're getting closer, try higher.")
            elif difference > 10:
                print("📈 A bit low! 🔥 You're warm! Try slightly higher.")
            else:
                print("📈 Very close but low! 🌟 You're hot! Just a bit higher.")
        else:
            # Enhanced hints for too high
            difference = guess - secret_number
            if difference > 100:
                print("📉 WAY TOO HIGH! 🔥 You're freezing cold! Try MUCH lower.")
            elif difference > 50:
                print("📉 Too high! 🥶 Getting warmer, but try much lower.")
            elif difference > 20:
                print("📉 Too high! 🌡️ You're getting closer, try lower.")
            elif difference > 10:
                print("📉 A bit high! 🔥 You're warm! Try slightly lower.")
            else:
                print("📉 Very close but high! 🌟 You're hot! Just a bit lower.")
    
    # Game over
    end_time = time.time()
    time_taken = round(end_time - start_time, 1)
    print(f"\n💥 Game Over! You've used all {max_attempts} attempts.")
    print(f"⏱️ Time taken: {time_taken} seconds")
    print(f"🎲 The number was {secret_number}")
    return False, 0, attempts, time_taken

def main():
    """Main program loop with enhanced statistics"""
    total_score = 0
    games_played = 0
    total_time = 0
    wins = 0
    
    print("🎮 Enhanced Number Guessing Game v2.0")
    print("🆕 New Features: Difficulty levels, scoring, enhanced hints!")
    
    while True:
        games_played += 1
        won, score, attempts, time_taken = play_game()
        
        # Update statistics
        total_score += score
        total_time += time_taken
        if won:
            wins += 1
        
        print("\n" + "=" * 50)
        if won:
            print("🏆 You won! Great job!")
        else:
            print("😔 Better luck next time!")
        
        # Show session statistics
        print(f"\n📈 Session Statistics:")
        print(f"🎮 Games played: {games_played}")
        print(f"🏆 Wins: {wins}")
        print(f"📊 Win rate: {(wins/games_played)*100:.1f}%")
        print(f"🎯 Total score: {total_score}")
        print(f"⏱️ Average time per game: {total_time/games_played:.1f}s")
        if total_score > 0:
            print(f"📈 Average score per game: {total_score/games_played:.0f}")
        
        # Ask to play again
        while True:
            play_again = input("\n🔄 Would you like to play again? (y/n): ").lower().strip()
            if play_again in ['y', 'yes']:
                break
            elif play_again in ['n', 'no']:
                print(f"\n👋 Thanks for playing! Final score: {total_score} points!")
                print("🎉 Come back soon for more guessing fun!")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")

if __name__ == "__main__":
    main()
