import os
import subprocess
import sys

def check_python_version():
    if sys.version_info < (3, 6):
        print("Error: Python 3.6 or higher is required")
        print("Current Python version: " + str(sys.version_info[0]) + "." + str(sys.version_info[1]))
        return False
    return True

def install_dependencies():
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("Failed to install dependencies")
        print("Please run: pip install -r requirements.txt")
        return False

def create_directories():
    directories = ["examples", "keys", "encrypted_files"]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print("Created directory: " + directory)

def main():
    print("=" * 50)
    print("    File Encryption Tool Setup")
    print("=" * 50)
    
    if not check_python_version():
        return
    
    create_directories()
    
    if install_dependencies():
        print("\nSetup completed successfully!")
        print("\nTo run the application:")
        print("python main.py")
    else:
        print("\nSetup failed!")

if __name__ == "__main__":
    main()