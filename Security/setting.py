"""
A simple script to demonstrate a custom, reversible password obfuscation scheme.
Note: This is for educational purposes and is NOT cryptographically secure.
"""

# --- Constants ---
# Define the character set and mappings once for efficiency.
CHAR_LIST = (
    ' a' 'b' 'c' 'd' 'e' 'f' 'g' 'h' 'i' 'j' 'k' 'l' 'm' 'n' 'o' 'p' 'q' 'r' 's' 't' 'u' 'v' 'w' 'x' 'y' 'z'
    'A' 'B' 'C' 'D' 'E' 'F' 'G' 'H' 'I' 'J' 'K' 'L' 'M' 'N' 'O' 'P' 'Q' 'R' 'S' 'T' 'U' 'V' 'W' 'X' 'Y' 'Z'
    '0' '1' '2' '3' '4' '5' '6' '7' '8' '9'
    '!' '@' '#' '$' '%' '^' '&' '*' '(' ')' '-' '_' '=' '+' '[' ']' '{' '}' ',' ';' ':' '.' '<' '>' '?' '/' '\\' '|'
)
CHAR_TO_INDEX = {char: i for i, char in enumerate(CHAR_LIST)}
INDEX_TO_CHAR = {i: char for i, char in enumerate(CHAR_LIST)}

SECRET_KEY = 42  # A simple key for our "encryption"
DELIMITER = '.'  # A delimiter to separate parts of the encrypted string


def encrypt_password(password_string):
    """
    Obfuscates a password string into a custom format.
    Format: [hex_lengths_joined_by_delimiter]DELIMITER[hex_strings_concatenated]
    """
    try:
        # Step 1: Convert password string to a list of numbers
        number_list = [CHAR_TO_INDEX[char] for char in password_string]
    except KeyError as e:
        print(f"Error: Character '{e.args[0]}' is not allowed in the password.")
        return None

    # Step 2: Perform the mathematical "encryption" using XOR
    encrypted_numbers = [num ^ SECRET_KEY for num in number_list]

    # Step 3: Convert numbers to uppercase hex strings (without the '0x' prefix)
    hex_list = [hex(num)[2:].upper() for num in encrypted_numbers]

    # Step 4: Get the length of each hex string
    hex_lengths = [str(len(h)) for h in hex_list]

    # Step 5: Assemble the final string
    lengths_part = DELIMITER.join(hex_lengths)
    hex_part = "".join(hex_list)

    return f"{lengths_part}{DELIMITER}{hex_part}"


def decrypt_password(encrypted_pass):
    """
    Reverses the obfuscation to retrieve the original password string.
    """
    try:
        # Step 1: Split the string into its two main parts
        lengths_part, hex_part = encrypted_pass.split(DELIMITER, 1)
        hex_lengths = [int(length) for length in lengths_part.split(DELIMITER)]

        # Step 2: Reconstruct the list of individual hex strings
        reconstructed_hex = []
        current_pos = 0
        for length in hex_lengths:
            hex_string = hex_part[current_pos : current_pos + length]
            reconstructed_hex.append(hex_string)
            current_pos += length

        # Step 3: Convert hex back to numbers
        encrypted_numbers = [int(h, 16) for h in reconstructed_hex]

        # Step 4: Reverse the mathematical "encryption"
        decrypted_numbers = [num ^ SECRET_KEY for num in encrypted_numbers]

        # Step 5: Convert numbers back to the final password string
        decrypted_chars = [INDEX_TO_CHAR.get(num, '?') for num in decrypted_numbers]
        return "".join(decrypted_chars)

    except (ValueError, IndexError) as e:
        print(f"Error: Decryption failed. The encrypted string may be corrupt. ({e})")
        return None


def main():
    """Main function to run the program."""
    original_password = input("Enter password: ")

    # Encrypt the password
    encrypted_string = encrypt_password(original_password)
    if not encrypted_string:
        return  # Stop if encryption failed

    print(f"\nOriginal:  '{original_password}'")
    print(f"Encrypted: '{encrypted_string}'")

    # Decrypt the password
    decrypted_string = decrypt_password(encrypted_string)
    if not decrypted_string:
        return  # Stop if decryption failed

    print(f"Decrypted: '{decrypted_string}'")

    # Verify the result
    if original_password == decrypted_string:
        print("\n✅ Success! Passwords match.")
    else:
        print("\n❌ Failure! Passwords do NOT match.")


if __name__ == "__main__":
    main()
