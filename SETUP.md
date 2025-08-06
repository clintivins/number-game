# 🚀 Setup Guide

This guide will help you set up and run the Number Guessing Game on your Windows system.

## 📋 Prerequisites

### 1. Install Python
- Download Python from [python.org](https://www.python.org/downloads/)
- **Important**: During installation, check "Add Python to PATH"
- Verify installation by opening Command Prompt and typing: `python --version`

### 2. Install Git (for GitHub integration)
- Download Git from [git-scm.com](https://git-scm.com/download/win)
- Use default installation settings
- Verify installation by opening Command Prompt and typing: `git --version`

## 🎮 Running the Game

### Option 1: Web Version (Recommended)
1. **Easy Setup**: Double-click `run_game.bat`
   - This will automatically install dependencies and start the server
   - Open your browser and go to `http://localhost:5000`

2. **Manual Setup**:
   ```cmd
   cd "c:\VS Projects\Test Game"
   python -m pip install -r requirements.txt
   python game.py
   ```

### Option 2: Console Version (Simple)
- Double-click `simple_game.py` or run: `python simple_game.py`
- This version runs entirely in the terminal

## 📤 Pushing to GitHub

### Easy Setup
1. Double-click `setup_git.bat` to initialize the repository

### Manual Setup
1. **Create GitHub Repository**:
   - Go to [github.com](https://github.com) and create a new repository
   - Don't initialize with README (we already have one)

2. **Initialize Local Repository**:
   ```cmd
   cd "c:\VS Projects\Test Game"
   git init
   git add .
   git commit -m "Initial commit: Python number guessing game with HTML frontend"
   ```

3. **Connect to GitHub**:
   ```cmd
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

## 🛠️ Troubleshooting

### Python Not Found
- Reinstall Python and ensure "Add Python to PATH" is checked
- Restart Command Prompt after installation

### Git Not Found
- Install Git from the official website
- Restart Command Prompt after installation

### Port Already in Use
- If port 5000 is busy, change the port in `game.py`:
  ```python
  app.run(debug=True, host='localhost', port=5001)  # Change 5000 to 5001
  ```

### Dependencies Issues
- Update pip: `python -m pip install --upgrade pip`
- Clear cache: `python -m pip cache purge`

## 📁 File Overview

- `game.py` - Main Flask web application
- `simple_game.py` - Console version of the game
- `templates/index.html` - Web interface
- `requirements.txt` - Python dependencies
- `run_game.bat` - Easy launcher for Windows
- `setup_git.bat` - Easy Git setup for Windows
- `README.md` - Project documentation
- `.gitignore` - Git ignore rules

## 🎯 Game Features

### Web Version
- Beautiful responsive interface
- Real-time feedback
- Confetti animation on win
- Progress tracking
- Mobile-friendly design

### Console Version
- Simple terminal interface
- Same game logic
- No dependencies required
- Quick to test

## 🤝 Need Help?

If you encounter any issues:
1. Check that Python and Git are properly installed
2. Make sure you're in the correct directory
3. Try running the console version first to test Python setup
4. Check Windows firewall settings if the web version doesn't load

Enjoy the game! 🎉
