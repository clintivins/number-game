import random
from flask import Flask, render_template, request, jsonify, session
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management

class NumberGuessingGame:
    def __init__(self):
        self.reset_game()
    
    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 10
        self.game_over = False
        self.won = False
    
    def make_guess(self, guess):
        if self.game_over:
            return {"error": "Game is over. Start a new game!"}
        
        try:
            guess = int(guess)
        except ValueError:
            return {"error": "Please enter a valid number!"}
        
        if guess < 1 or guess > 100:
            return {"error": "Please enter a number between 1 and 100!"}
        
        self.attempts += 1
        
        if guess == self.secret_number:
            self.game_over = True
            self.won = True
            return {
                "result": "correct",
                "message": f"🎉 Congratulations! You guessed it in {self.attempts} attempts!",
                "attempts": self.attempts,
                "game_over": True,
                "won": True
            }
        elif guess < self.secret_number:
            hint = "📈 Too low! Try a higher number."
        else:
            hint = "📉 Too high! Try a lower number."
        
        if self.attempts >= self.max_attempts:
            self.game_over = True
            return {
                "result": "game_over",
                "message": f"💥 Game Over! The number was {self.secret_number}. You used all {self.max_attempts} attempts.",
                "attempts": self.attempts,
                "game_over": True,
                "won": False,
                "secret_number": self.secret_number
            }
        
        remaining = self.max_attempts - self.attempts
        return {
            "result": "continue",
            "message": hint,
            "attempts": self.attempts,
            "remaining": remaining,
            "game_over": False
        }

# Create a global game instance
game = NumberGuessingGame()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guess', methods=['POST'])
def guess():
    data = request.get_json()
    guess_value = data.get('guess')
    
    result = game.make_guess(guess_value)
    return jsonify(result)

@app.route('/new_game', methods=['POST'])
def new_game():
    game.reset_game()
    return jsonify({"message": "New game started! Guess a number between 1 and 100."})

@app.route('/game_status', methods=['GET'])
def game_status():
    return jsonify({
        "attempts": game.attempts,
        "max_attempts": game.max_attempts,
        "remaining": game.max_attempts - game.attempts,
        "game_over": game.game_over,
        "won": game.won
    })

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
