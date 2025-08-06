# 🎯 Number Guessing Game

A fun and interactive number guessing game built with Python Flask backend and HTML/CSS/JavaScript frontend.

## 🎮 How to Play

- The computer thinks of a random number between 1 and 100
- You have 10 attempts to guess the correct number
- After each guess, you'll get a hint whether your guess is too high or too low
- Try to guess the number in as few attempts as possible!

## 🚀 Features

- **Interactive Web Interface**: Beautiful, responsive design that works on all devices
- **Real-time Feedback**: Instant hints and progress tracking
- **Attempt Counter**: Keep track of your guesses and remaining attempts
- **Confetti Animation**: Celebrate when you win!
- **New Game Function**: Start fresh anytime
- **Input Validation**: Ensures only valid numbers between 1-100 are accepted

## 🛠️ Installation & Setup

### Quick Start (Windows)
1. **Easy Setup**: Double-click `run_game.bat` to automatically install dependencies and start the game
2. **Open your browser** and go to `http://localhost:5000`

### Manual Setup
1. **Install Python** (3.7 or higher) from [python.org](https://python.org/downloads/)
2. **Clone/Download this repository**
3. **Install dependencies**: `python -m pip install -r requirements.txt`
4. **Run the game**: `python game.py`
5. **Open your browser** and go to `http://localhost:5000`

### Alternative: Console Version
Run `python simple_game.py` for a terminal-based version (no web browser needed).

📋 **Need detailed setup instructions?** See [SETUP.md](SETUP.md) for comprehensive Windows setup guide.

## 📁 Project Structure

```
Test Game/
├── game.py              # Flask backend with game logic
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
└── templates/
    └── index.html      # Frontend HTML with CSS and JavaScript
```

## 🎯 Game Logic

- **Backend (Python/Flask)**: Handles game state, number generation, guess validation, and scoring
- **Frontend (HTML/CSS/JS)**: Provides an interactive user interface with animations and real-time updates
- **RESTful API**: Communication between frontend and backend through JSON endpoints

## 🔧 API Endpoints

- `GET /` - Serve the main game page
- `POST /guess` - Submit a guess and get feedback
- `POST /new_game` - Start a new game
- `GET /game_status` - Get current game statistics

## 🎨 Design Features

- **Gradient Background**: Beautiful purple gradient backdrop
- **Glassmorphism Effect**: Modern frosted glass design
- **Responsive Layout**: Works perfectly on desktop and mobile
- **Smooth Animations**: Hover effects and transitions
- **Visual Feedback**: Color-coded messages (success, error, info)

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🎉 Enjoy the Game!

Have fun guessing numbers and try to beat your best score!
