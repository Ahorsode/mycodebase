import datetime
import os
import platform

class PasswordEncryptor:
    """A simple password encryption/decryption system."""
    
    def __init__(self):
        self.charset = ' abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+[]{},;:.<>?/\\|'
        self.multiplier = 437
        self.save_file = "encrypted_passwords.txt"
    
    def encrypt(self, password):
        """Encrypt a password and return the encrypted string."""
        if not password:
            return None
        
        # Convert password to indices
        indices = self._password_to_indices(password)
        
        # Multiply each index
        encrypted_values = [idx * self.multiplier for idx in indices]
        
        # Convert to hex
        hex_values = [hex(val)[2:].upper() for val in encrypted_values]
        
        # Create length prefix
        lengths = ''.join(str(len(h)) for h in hex_values)
        
        # Combine everything
        encrypted = lengths + ''.join(hex_values) + str(len(password))
        
        return encrypted
    
    def decrypt(self, encrypted):
        """Decrypt an encrypted password string."""
        if not encrypted:
            return None
        
        try:
            # Extract original password length
            password_len = self._extract_password_length(encrypted)
            
            # Extract length prefix
            lengths = list(encrypted[:password_len])
            
            # Calculate positions
            len_str_length = password_len
            password_len_digits = len(str(password_len))
            hex_start = len_str_length
            hex_end = len(encrypted) - password_len_digits
            
            # Extract hex values
            hex_string = encrypted[hex_start:hex_end]
            
            # Reconstruct hex chunks
            hex_chunks = self._reconstruct_hex_chunks(hex_string, lengths)
            
            # Convert hex to decimal and divide
            indices = [int(h, 16) // self.multiplier for h in hex_chunks]
            
            # Convert indices back to characters
            password = self._indices_to_password(indices)
            
            return password
            
        except Exception as e:
            return f"Decryption error: {str(e)}"
    
    def _password_to_indices(self, password):
        """Convert password characters to their charset indices."""
        indices = []
        for char in password:
            try:
                idx = self.charset.index(char)
                indices.append(idx)
            except ValueError:
                raise ValueError(f"Character '{char}' not in supported charset")
        return indices
    
    def _indices_to_password(self, indices):
        """Convert charset indices back to password characters."""
        return ''.join(self.charset[idx] for idx in indices)
    
    def _extract_password_length(self, encrypted):
        """Extract the original password length from the encrypted string."""
        last_digit = int(encrypted[-1])
        
        if last_digit < 8:
            # Two-digit length
            return int(encrypted[-2:])
        else:
            # Single-digit length
            return last_digit
    
    def _reconstruct_hex_chunks(self, hex_string, lengths):
        """Reconstruct individual hex values using their lengths."""
        chunks = []
        pos = 0
        
        for length in lengths:
            length = int(length)
            chunk = hex_string[pos:pos + length]
            chunks.append(chunk)
            pos += length
        
        return chunks

    def save_to_file(self, password, encrypted):
        """Save password and encryption to a text file."""
        try:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            with open(self.save_file, 'a') as f:
              
                f.write(f"Original Password: {password}\n")
                f.write(f"Encrypted: {encrypted}\n")
           
            
            return True
        except Exception as e:
            print(f"Error saving to file: {str(e)}")
            return False

def clear_console():
    """Clears the console screen."""
    command = 'cls' if platform.system().lower() == 'windows' else 'clear'
    os.system(command)


def main():
    """Main program interface."""
    encryptor = PasswordEncryptor()
    clear_console()
    
    print("=== Password Encryption System ===\n")
    
    while True:
        print("\n1. Encrypt password")
        print("2. Decrypt password")
        print("3. View saved passwords")
        print("4. Exit")
        choice = input("\nChoose an option: ").strip()
        
        clear_console()
        if choice == '1':
            password = input("\nEnter password to encrypt: ")
            encrypted = encryptor.encrypt(password)
            
            if encrypted:
                print(f"\nOriginal Password: {password}")
                print(f"Encrypted: {encrypted}")
                
                # Ask if user wants to save
                save = input("\nSave to file? (y/n): ").strip().lower()
                if save == 'y':
                    if encryptor.save_to_file(password, encrypted):
                        print(f"✓ Saved to {encryptor.save_file}")
                    else:
                        print("✗ Failed to save")
                input("\nPress Enter to return to the menu...")
        
        elif choice == '2':
            encrypted = input("\nEnter encrypted password: ")
            decrypted = encryptor.decrypt(encrypted)
            print(f"\nDecrypted Password: {decrypted}")
            input("\nPress Enter to return to the menu...")
        
        elif choice == '3':
            try:
                with open(encryptor.save_file, 'r') as f:
                    content = f.read()
                    if content:
                        print("\n--- Saved Passwords ---")
                        print(content)
                    else:
                        print("\nNo passwords saved yet.")
            except FileNotFoundError:
                print("\nNo passwords saved yet.")
            input("\nPress Enter to return to the menu...")
        
        elif choice == '4':
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid option. Please try again.")
        clear_console()


if __name__ == "__main__":
    main()