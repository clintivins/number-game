@echo off
echo Setting up Git repository for Number Guessing Game...
echo.

REM Check if Git is installed
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Git is not installed.
    echo Please install Git from https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

REM Initialize repository
echo Initializing Git repository...
git init

REM Add all files
echo Adding files to repository...
git add .

REM Make initial commit
echo Making initial commit...
git commit -m "Initial commit: Python number guessing game with HTML frontend"

echo.
echo Repository setup complete!
echo.
echo To push to GitHub:
echo 1. Create a new repository on GitHub
echo 2. Copy the repository URL
echo 3. Run: git remote add origin [your-repo-url]
echo 4. Run: git branch -M main
echo 5. Run: git push -u origin main
echo.
pause
