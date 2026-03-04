class PasswordEncryptor:
    """A simple password encryption/decryption system."""
    
    def __init__(self):
        self.charset = ' abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+[]{},;:.<>?/\\|'
        self.multiplier = 437
    
    def encrypt(self, password):
        """Encrypt a password and return the encrypted string with all stages."""
        stages = {
            'original': password,
            'indices': [],
            'multiplied': [],
            'hex_values': [],
            'lengths': '',
            'final_encrypted': ''
        }
        
        if not password:
            return None
        
        # Stage 1: Convert password to indices
        stages['indices'] = self._password_to_indices(password)
        print(f"\nStage 1 - Character Indices: {stages['indices']}")
        print(f"  → Each character is converted to its position in the charset")
        print(f"  → Example: 'H' is at position {self.charset.index('H') if 'H' in password else 'N/A'}")
        
        # Stage 2: Multiply each index
        stages['multiplied'] = [idx * self.multiplier for idx in stages['indices']]
        print(f"\nStage 2 - Multiplied by {self.multiplier}: {stages['multiplied']}")
        print(f"  → Each index is multiplied by {self.multiplier} to scramble the values")
        
        # Stage 3: Convert to hex
        stages['hex_values'] = [hex(val)[2:].upper() for val in stages['multiplied']]
        print(f"\nStage 3 - Hex Values: {stages['hex_values']}")
        print(f"  → Decimal numbers converted to hexadecimal (base 16)")
        print(f"  → Example: {stages['multiplied'][0]} → {stages['hex_values'][0]}")
        
        # Stage 4: Create length prefix
        stages['lengths'] = ''.join(str(len(h)) for h in stages['hex_values'])
        print(f"\nStage 4 - Hex Lengths: {stages['lengths']}")
        print(f"  → Records how many characters each hex value has")
        print(f"  → Needed to split the hex values back apart during decryption")
        
        # Stage 5: Combine everything
        stages['final_encrypted'] = stages['lengths'] + ''.join(stages['hex_values']) + str(len(password))
        print(f"\nStage 5 - Final Encrypted: {stages['final_encrypted']}")
        print(f"  → Format: [lengths][hex_values][password_length]")
        print(f"  → Lengths: '{stages['lengths']}'")
        print(f"  → Hex data: '{''.join(stages['hex_values'])}'")
        print(f"  → Password length: '{len(password)}'")
        
        return stages
    
    def decrypt(self, encrypted):
        """Decrypt an encrypted password string and show all stages."""
        stages = {
            'encrypted_input': encrypted,
            'password_length': 0,
            'lengths': [],
            'hex_string': '',
            'hex_chunks': [],
            'divided_values': [],
            'indices': [],
            'final_password': ''
        }
        
        if not encrypted:
            return None
        
        try:
            print(f"\n--- Decryption Process ---")
            print(f"\nStage 1 - Encrypted Input: {encrypted}")
            print(f"  → This is the scrambled password we need to decode")
            
            # Stage 2: Extract original password length
            stages['password_length'] = self._extract_password_length(encrypted)
            print(f"\nStage 2 - Original Password Length: {stages['password_length']}")
            print(f"  → Found at the end of encrypted string: last digit(s) = {encrypted[-2:] if len(encrypted) > 1 else encrypted[-1]}")
            print(f"  → This tells us the original password had {stages['password_length']} characters")
            
            # Stage 3: Extract length prefix
            stages['lengths'] = list(encrypted[:stages['password_length']])
            print(f"\nStage 3 - Hex Lengths: {stages['lengths']}")
            print(f"  → First {stages['password_length']} characters contain length metadata")
            print(f"  → Each number tells us how long each hex value is")
            
            # Stage 4: Extract hex values
            len_str_length = stages['password_length']
            password_len_digits = len(str(stages['password_length']))
            hex_start = len_str_length
            hex_end = len(encrypted) - password_len_digits
            stages['hex_string'] = encrypted[hex_start:hex_end]
            print(f"\nStage 4 - Hex String: {stages['hex_string']}")
            print(f"  → Extracted from position {hex_start} to {hex_end}")
            print(f"  → This is all hex values concatenated together")
            
            # Stage 5: Reconstruct hex chunks
            stages['hex_chunks'] = self._reconstruct_hex_chunks(stages['hex_string'], stages['lengths'])
            print(f"\nStage 5 - Hex Chunks: {stages['hex_chunks']}")
            print(f"  → Used the length metadata to split hex string into individual values")
            print(f"  → Example: first hex chunk '{stages['hex_chunks'][0]}' has length {len(stages['hex_chunks'][0])}")
            
            # Stage 6: Convert hex to decimal and divide
            stages['divided_values'] = [int(h, 16) for h in stages['hex_chunks']]
            print(f"\nStage 6 - Decimal Values: {stages['divided_values']}")
            print(f"  → Converted each hex value back to decimal")
            print(f"  → Example: {stages['hex_chunks'][0]} → {stages['divided_values'][0]}")
            
            stages['indices'] = [val // self.multiplier for val in stages['divided_values']]
            print(f"\nStage 7 - Divided by {self.multiplier}: {stages['indices']}")
            print(f"  → Reversed the multiplication to get original character indices")
            print(f"  → Example: {stages['divided_values'][0]} ÷ {self.multiplier} = {stages['indices'][0]}")
            
            # Stage 8: Convert indices back to characters
            stages['final_password'] = self._indices_to_password(stages['indices'])
            print(f"\nStage 8 - Final Password: '{stages['final_password']}'")
            print(f"  → Converted indices back to characters using the charset")
            print(f"  → Example: index {stages['indices'][0]} → '{self.charset[stages['indices'][0]]}'")
            
            return stages
            
        except Exception as e:
            print(f"Decryption error: {str(e)}")
            return None
    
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
    
    print("=== Password Encryption System ===")
    print("(Shows all transformation stages)\n")
    
    while True:
        print("\n1. Encrypt password")
        print("2. Decrypt password")
        print("3. Exit")
        choice = input("\nChoose an option: ").strip()
        
        if choice == '1':
            password = input("\nEnter password to encrypt: ")
            print(f"\n--- Encryption Process ---")
            print(f"Original Password: '{password}'")
            stages = encryptor.encrypt(password)
            if stages:
                print(f"\n✓ FINAL ENCRYPTED STRING: {stages['final_encrypted']}")
        
        elif choice == '2':
            encrypted = input("\nEnter encrypted password: ")
            stages = encryptor.decrypt(encrypted)
            if stages:
                print(f"\n✓ FINAL DECRYPTED PASSWORD: '{stages['final_password']}'")
        
        elif choice == '3':
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()