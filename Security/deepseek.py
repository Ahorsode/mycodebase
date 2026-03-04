from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import unpad
import hashlib

# The ciphertext hex string
ciphertext_hex = "44433444444331344444443334434433364CD12E17A3E8892743725F70AA6EF52743206FBF336A036A70AA74147933777E725F2AAD17E636ABF36D42AAD22241B527436EF530"

# Convert hex to bytes
ciphertext_bytes = bytes.fromhex(ciphertext_hex)

# Key derivation: MD5("437") for AES-128
key = hashlib.md5(b"437").digest()  # 16-byte key for AES-128

# Try IV length = 16 bytes (common with AES-CBC)
iv = ciphertext_bytes[:16]
encrypted_data = ciphertext_bytes[16:]

# Decrypt
cipher = AES.new(key, AES.MODE_CBC, iv)
decrypted_padded = cipher.decrypt(encrypted_data)

# Remove PKCS#7 padding
decrypted = unpad(decrypted_padded, AES.block_size)

print("Decrypted:", decrypted.decode('utf-8', errors='ignore'))