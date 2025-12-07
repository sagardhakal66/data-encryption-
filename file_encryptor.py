import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64

class FileEncryptor:
    def __init__(self):
        self.key = None
        self.key_directory = "keys"
        
        if not os.path.exists(self.key_directory):
            os.makedirs(self.key_directory)
            print("Created directory: keys")

    def generate_key_from_password(self, password, salt=None):
        if salt is None:
            salt = os.urandom(16)
            
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key

    def generate_random_key(self):
        return Fernet.generate_key()

    def save_key(self, key, key_name="encryption_key"):
        key_file_path = os.path.join(self.key_directory, key_name + ".key")
        
        with open(key_file_path, 'wb') as key_file:
            key_file.write(key)
        
        print("Key saved to: " + key_file_path)
        return key_file_path

    def load_key(self, key_path):
        try:
            with open(key_path, 'rb') as key_file:
                self.key = key_file.read()
            print("Key loaded successfully from: " + key_path)
            return self.key
        except FileNotFoundError:
            print("Error: Key file not found at " + key_path)
            return None
        except Exception as e:
            print("Error loading key: " + str(e))
            return None

    def caesar_cipher_encrypt(self, text, shift=3):
        encrypted_text = ""
        
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                encrypted_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
                encrypted_text += encrypted_char
            else:
                encrypted_text += char
        
        return encrypted_text

    def caesar_cipher_decrypt(self, text, shift=3):
        return self.caesar_cipher_encrypt(text, -shift)

    def fernet_encrypt_data(self, data):
        if not self.key:
            print("No encryption key loaded!")
            return None
        
        try:
            fernet = Fernet(self.key)
            encrypted_data = fernet.encrypt(data.encode('utf-8'))
            return encrypted_data
        except Exception as e:
            print("Encryption error: " + str(e))
            return None

    def fernet_decrypt_data(self, encrypted_data):
        if not self.key:
            print("No encryption key loaded!")
            return None
        
        try:
            fernet = Fernet(self.key)
            decrypted_data = fernet.decrypt(encrypted_data)
            return decrypted_data.decode('utf-8')
        except Exception as e:
            print("Decryption error: " + str(e))
            return None

    def encrypt_file(self, input_path, output_path=None, method='caesar', shift=3, key_path=None):
        try:
            if not os.path.exists(input_path):
                print("Error: Input file not found: " + input_path)
                return False
            
            print("Reading file: " + input_path)
            with open(input_path, 'r', encoding='utf-8') as file:
                original_content = file.read()
            
            if method == 'caesar':
                print("Using Caesar cipher encryption...")
                encrypted_content = self.caesar_cipher_encrypt(original_content, shift)
                
            elif method == 'fernet':
                print("Using Fernet encryption...")
                
                if key_path:
                    if not self.load_key(key_path):
                        return False
                elif not self.key:
                    print("Generating new encryption key...")
                    self.key = self.generate_random_key()
                    key_saved_path = self.save_key(self.key, "auto_generated_key")
                    print("Save this key for decryption: " + key_saved_path)
                
                encrypted_bytes = self.fernet_encrypt_data(original_content)
                if not encrypted_bytes:
                    return False
                
                encrypted_content = base64.urlsafe_b64encode(encrypted_bytes).decode('ascii')
                
            else:
                print("Unknown encryption method: " + method)
                return False
            
            if not output_path:
                input_dir = os.path.dirname(input_path)
                input_filename = os.path.basename(input_path)
                name, ext = os.path.splitext(input_filename)
                output_path = os.path.join(input_dir, name + "_encrypted" + ext)
            
            print("Writing encrypted file: " + output_path)
            with open(output_path, 'w', encoding='utf-8') as file:
                file.write(encrypted_content)
            
            print("File encrypted successfully: " + output_path)
            return True
            
        except Exception as e:
            print("Encryption failed: " + str(e))
            return False

    def decrypt_file(self, input_path, output_path=None, method='caesar', shift=3, key_path=None):
        try:
            if not os.path.exists(input_path):
                print("Error: Input file not found: " + input_path)
                return False
            
            print("Reading encrypted file: " + input_path)
            with open(input_path, 'r', encoding='utf-8') as file:
                encrypted_content = file.read()
            
            if method == 'caesar':
                print("Using Caesar cipher decryption...")
                decrypted_content = self.caesar_cipher_decrypt(encrypted_content, shift)
                
            elif method == 'fernet':
                print("Using Fernet decryption...")
                
                if key_path:
                    if not self.load_key(key_path):
                        return False
                elif not self.key:
                    print("No key provided for Fernet decryption!")
                    return False
                
                try:
                    encrypted_bytes = base64.urlsafe_b64decode(encrypted_content.encode('ascii'))
                except Exception as e:
                    print("Error decoding encrypted data: " + str(e))
                    return False
                
                decrypted_content = self.fernet_decrypt_data(encrypted_bytes)
                if not decrypted_content:
                    return False
                    
            else:
                print("Unknown decryption method: " + method)
                return False
            
            if not output_path:
                input_dir = os.path.dirname(input_path)
                input_filename = os.path.basename(input_path)
                name, ext = os.path.splitext(input_filename)
                
                if name.endswith('_encrypted'):
                    name = name[:-10]
                output_path = os.path.join(input_dir, name + "_decrypted" + ext)
            
            print("Writing decrypted file: " + output_path)
            with open(output_path, 'w', encoding='utf-8') as file:
                file.write(decrypted_content)
            
            print("File decrypted successfully: " + output_path)
            return True
            
        except Exception as e:
            print("Decryption failed: " + str(e))
            return False

    def display_file_info(self, file_path):
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            print("File: " + file_path)
            print("Size: " + str(file_size) + " bytes")
        else:
            print("File not found: " + file_path)