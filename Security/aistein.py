class PasswordEncryptor:
    """A simple password encryption/decryption system."""
    
    def __init__(self):
        self.charset = ' abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+[]{},;:.<>?/\\|'
        self.multiplier = 437
    
    def encrypt(self, password):
        """Encrypt a password and return the encrypted string."""
        asset=[]
        if not password:
            return None
        
        # Convert password to indices
        indices = self._password_to_indices(password)
        asset.append(indices)
        
        # Multiply each index
        encrypted_values = [idx * self.multiplier for idx in indices]
        print(encrypted_values)
        asset.append(encrypted_values)
        # Convert to hex
        hex_values = [hex(val)[2:].upper() for val in encrypted_values]
        print(hex_values)
        asset.append(hex_values)
        # Create length prefix (stores length of each hex value)
        lengths = ''.join(str(len(h)) for h in hex_values)
        print(lengths)
        asset.append(lengths)
        
        # Combine: lengths + hex_values + password_length
        encrypted = lengths + ''.join(hex_values) + str(len(password))
        asset.append(encrypted)
        return asset
    
    def decrypt(self, encrypted):
        """Decrypt an encrypted password string."""
        if not encrypted:
            return None
        
        try:
            # Extract original password length from end
            password_len = self._extract_password_length(encrypted)
            
            # Extract length prefix
            lengths = list(encrypted[:password_len])
            
            # Calculate where hex values start
            len_str_length = password_len
            password_len_digits = len(str(password_len))
            hex_start = len_str_length
            hex_end = len(encrypted) - password_len_digits
            
            # Extract hex values
            hex_string = encrypted[hex_start:hex_end]
            
            # Reconstruct hex chunks using lengths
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


def main():
    """Main program interface."""
    encryptor = PasswordEncryptor()
    
    print("=== Password Encryption System ===\n")
    
    while True:
        print("1. Encrypt password")
        print("2. Decrypt password")
        print("3. Exit")
        choice = input("\nChoose an option: ").strip()
        
        if choice == '1':
            password = input("Enter password to encrypt: ")
            encrypted = encryptor.encrypt(password)
            print(f"\nEncrypted: {encrypted}\n")
        
        elif choice == '2':
            encrypted = input("Enter encrypted password: ")
            decrypted = encryptor.decrypt(encrypted)
            print(f"\nDecrypted: {decrypted}\n")
        
        elif choice == '3':
            print("Goodbye!")
            break
        
        else:
            print("Invalid option. Please try again.\n")


if __name__ == "__main__":
    main()