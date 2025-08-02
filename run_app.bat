@echo off
echo ========================================
echo    Flight Price Predictor
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

REM Check if model file exists
if not exist "flight_price_model.joblib" (
    echo Training the model...
    python flight_price_model.py
    if errorlevel 1 (
        echo ERROR: Failed to train the model
        pause
        exit /b 1
    )
)

echo Starting the web application...
echo.
echo The application will be available at: http://localhost:8501
echo Press Ctrl+C to stop the application
echo.

streamlit run app.py

pause 