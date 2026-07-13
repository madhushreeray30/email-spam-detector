@echo off
REM Simple download and train script
REM Just run this!

echo.
echo ============================================
echo  Download Dataset & Train ML Model
echo ============================================
echo.

cd /d "%~dp0"

echo [1/2] Downloading dataset...
python download_dataset.py

if not exist "spam.csv" (
    echo.
    echo ERROR: Dataset download failed!
    echo Please try:
    echo 1. Check internet connection
    echo 2. Make sure you have 10MB free space
    echo 3. Run the script again
    echo.
    pause
    exit /b 1
)

echo.
echo [2/2] Training ML model...
python train_advanced.py

if %errorlevel% neq 0 (
    echo Training failed!
    pause
    exit /b 1
)

echo.
echo ============================================
echo  Training Complete!
echo ============================================
echo.
echo Next: npm start
echo Then: http://localhost:3001
echo.
pause
