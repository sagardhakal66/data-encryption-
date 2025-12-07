import os
import sys
from file_encryptor import FileEncryptor

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_banner():
    print("=" * 50)
    print("            FILE ENCRYPTION/DECRYPTION TOOL")
    print("=" * 50)
    print()

def check_dependencies():
    try:
        from cryptography.fernet import Fernet
        return True
    except ImportError:
        print("MISSING DEPENDENCIES")
        print("The 'cryptography' library is required but not installed.")
        print()
        print("To install, run:")
        print("pip install cryptography")
        print()
        print("Or install from requirements.txt:")
        print("pip install -r requirements.txt")
        return False

def create_example_files():
    examples_dir = "examples"
    if not os.path.exists(examples_dir):
        os.makedirs(examples_dir)
    
    sample_content = """Hello! This is a sample text file for encryption testing.
You can encrypt this file using either:
1. Caesar Cipher - Simple character shifting
2. Fernet Encryption - Strong cryptographic encryption

Try both methods to see the difference!
"""
    sample_path = os.path.join(examples_dir, "sample.txt")
    with open(sample_path, 'w') as f:
        f.write(sample_content)
    
    print("Created example file: " + sample_path)
    return sample_path

def main():
    if not check_dependencies():
        sys.exit(1)
    
    encryptor = FileEncryptor()
    
    while True:
        clear_screen()
        display_banner()
        
        print("MAIN MENU:")
        print("1. Encrypt a File")
        print("2. Decrypt a File")
        print("3. Manage Encryption Keys")
        print("4. Create Example Files")
        print("5. Display File Information")
        print("6. Exit")
        print()
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                clear_screen()
                print("FILE ENCRYPTION")
                print("-" * 40)
                
                file_path = input("Enter the path to the file to encrypt: ").strip()
                if not file_path:
                    print("No file path provided!")
                    input("Press Enter to continue...")
                    continue
                
                print("\nChoose encryption method:")
                print("1. Caesar Cipher (Simple, for learning)")
                print("2. Fernet Encryption (Secure, for real use)")
                method_choice = input("Enter choice (1 or 2): ").strip()
                
                if method_choice == '1':
                    method = 'caesar'
                    try:
                        shift_input = input("Enter shift value for Caesar cipher (default 3): ")
                        shift = int(shift_input) if shift_input else 3
                    except ValueError:
                        shift = 3
                        print("Using default shift value: 3")
                    key_path = None
                elif method_choice == '2':
                    method = 'fernet'
                    shift = 3
                    key_option = input("Use existing key? (y/n): ").strip().lower()
                    if key_option == 'y':
                        key_path = input("Enter path to key file: ").strip()
                    else:
                        key_path = None
                else:
                    print("Invalid method choice!")
                    input("Press Enter to continue...")
                    continue
                
                output_path = input("Enter output path (optional, press Enter for auto): ").strip()
                if not output_path:
                    output_path = None
                
                print("\nEncrypting file...")
                success = encryptor.encrypt_file(
                    input_path=file_path,
                    output_path=output_path,
                    method=method,
                    shift=shift,
                    key_path=key_path
                )
                
                if success:
                    print("Encryption completed successfully!")
                else:
                    print("Encryption failed!")
                
                input("Press Enter to continue...")
            
            elif choice == '2':
                clear_screen()
                print("FILE DECRYPTION")
                print("-" * 40)
                
                file_path = input("Enter the path to the file to decrypt: ").strip()
                if not file_path:
                    print("No file path provided!")
                    input("Press Enter to continue...")
                    continue
                
                print("\nChoose decryption method:")
                print("1. Caesar Cipher")
                print("2. Fernet Encryption")
                method_choice = input("Enter choice (1 or 2): ").strip()
                
                if method_choice == '1':
                    method = 'caesar'
                    try:
                        shift_input = input("Enter shift value used for encryption (default 3): ")
                        shift = int(shift_input) if shift_input else 3
                    except ValueError:
                        shift = 3
                        print("Using default shift value: 3")
                    key_path = None
                elif method_choice == '2':
                    method = 'fernet'
                    shift = 3
                    key_path = input("Enter path to key file: ").strip()
                    if not key_path:
                        print("Key file path required for Fernet decryption!")
                        input("Press Enter to continue...")
                        continue
                else:
                    print("Invalid method choice!")
                    input("Press Enter to continue...")
                    continue
                
                output_path = input("Enter output path (optional, press Enter for auto): ").strip()
                if not output_path:
                    output_path = None
                
                print("\nDecrypting file...")
                success = encryptor.decrypt_file(
                    input_path=file_path,
                    output_path=output_path,
                    method=method,
                    shift=shift,
                    key_path=key_path
                )
                
                if success:
                    print("Decryption completed successfully!")
                else:
                    print("Decryption failed!")
                
                input("Press Enter to continue...")
            
            elif choice == '3':
                clear_screen()
                print("KEY MANAGEMENT")
                print("-" * 40)
                
                print("1. Generate New Random Key")
                print("2. Generate Key from Password")
                print("3. Load Existing Key")
                print("4. Back to Main Menu")
                
                key_choice = input("Enter your choice (1-4): ").strip()
                
                if key_choice == '1':
                    key_name = input("Enter name for key file (without .key extension): ").strip()
                    if not key_name:
                        key_name = "new_key"
                    
                    key = encryptor.generate_random_key()
                    key_path = encryptor.save_key(key, key_name)
                    print("New key generated and saved: " + key_path)
                
                elif key_choice == '2':
                    password = input("Enter password for key generation: ").strip()
                    if not password:
                        print("Password cannot be empty!")
                    else:
                        key_name = input("Enter name for key file: ").strip()
                        if not key_name:
                            key_name = "password_key"
                        key = encryptor.generate_key_from_password(password)
                        key_path = encryptor.save_key(key, key_name)
                        print("Key generated from password and saved: " + key_path)
                
                elif key_choice == '3':
                    key_path = input("Enter path to key file: ").strip()
                    if key_path and os.path.exists(key_path):
                        encryptor.load_key(key_path)
                    else:
                        print("Key file not found!")
                
                input("Press Enter to continue...")
            
            elif choice == '4':
                clear_screen()
                print("CREATING EXAMPLE FILES")
                print("-" * 40)
                
                example_path = create_example_files()
                print("Example files created in 'examples' directory")
                print("You can use: " + example_path + " for testing")
                
                input("Press Enter to continue...")
            
            elif choice == '5':
                clear_screen()
                print("FILE INFORMATION")
                print("-" * 40)
                
                file_path = input("Enter file path to inspect: ").strip()
                if file_path:
                    encryptor.display_file_info(file_path)
                else:
                    print("No file path provided!")
                
                input("Press Enter to continue...")
            
            elif choice == '6':
                print("\nThank you for using the File Encryption Tool!")
                print("Stay secure!")
                break
            
            else:
                print("Invalid choice! Please enter 1-6.")
                input("Press Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user. Goodbye!")
            break
        except Exception as e:
            print("Unexpected error: " + str(e))
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()