@echo off
REM Automated Kaggle Setup & Training
REM Just double-click this file!

echo.
echo ============================================
echo  Email Spam Detector - Kaggle ML Training
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed!
    echo Please install Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Checking dependencies...
python -c "import sklearn, pandas, joblib" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing missing packages...
    pip install scikit-learn pandas joblib
)
echo OK

echo.
echo [2/4] Setting up Kaggle credentials...
echo.
echo Before continuing:
echo 1. Go to https://www.kaggle.com/settings/account
echo 2. Click "Create New API Token"
echo 3. Move kaggle.json to: C:\Users\%USERNAME%\.kaggle\
echo.
pause

echo.
echo [3/4] Running setup script...
python setup_kaggle.py

if %errorlevel% neq 0 (
    echo Setup failed!
    pause
    exit /b 1
)

echo.
echo ============================================
echo  Setup Complete!
echo ============================================
echo.
echo Next: Run "npm start" to start the server
echo Then open: http://localhost:3001
echo.

pause
