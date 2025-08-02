import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    return True

def train_model():
    """Train the flight price prediction model"""
    print("Training the model...")
    try:
        subprocess.check_call([sys.executable, "flight_price_model.py"])
        print("✅ Model trained successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error training model: {e}")
        return False

def start_app():
    """Start the Streamlit application"""
    print("Starting the Streamlit app...")
    try:
        # Check if model file exists
        if not os.path.exists("flight_price_model.joblib"):
            print("❌ Model file not found! Please train the model first.")
            return False
        
        # Start Streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501"])
        return True
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
        return True
    except Exception as e:
        print(f"❌ Error starting app: {e}")
        return False

def main():
    """Main deployment function"""
    print("🚀 Flight Price Predictor - Deployment")
    print("=" * 50)
    
    # Check if data files exist
    if not os.path.exists("Data_Train.xlsx"):
        print("❌ Data_Train.xlsx not found! Please ensure the data file is in the current directory.")
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Train model
    if not train_model():
        return
    
    # Start app
    print("\n🌐 Starting web application...")
    print("The app will be available at: http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    start_app()

if __name__ == "__main__":
    main() 