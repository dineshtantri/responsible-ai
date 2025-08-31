import os
import subprocess
import sys

def install_requirements():
    """Install required packages for responsible AI examples"""
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("Installation complete!")

def create_directories():
    """Create necessary directories for the project"""
    directories = [
        "data",
        "examples", 
        "utils",
        "notebooks",
        "results"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")

if __name__ == "__main__":
    create_directories()
    install_requirements()