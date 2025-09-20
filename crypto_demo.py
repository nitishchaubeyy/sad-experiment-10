# crypto_demo.py
# Import necessary libraries
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import os

def demonstrate_symmetric_encryption(plain_text):
    """
    Demonstrates AES symmetric encryption and decryption.
    AES is a block cipher, and we use GCM mode, which is a modern,
    secure mode of operation that provides both confidentiality and integrity.
    """
    print("--- 1. Symmetric Encryption (AES) Demonstration ---")
    print(f"Original Text: '{plain_text}'\n")

    # The key must be 16, 24, or 32 bytes long for AES.
    # We generate a random 16-byte (128-bit) key.
    key = get_random_bytes(16)
    print(f"Generated AES Key (16 bytes): {key.hex()}")

    # --- Encryption ---
    # Create a new AES cipher object in GCM mode.
    cipher = AES.new(key, AES.MODE_GCM)
    
    # Encrypt the plaintext. GCM mode returns the ciphertext and an authentication tag.
    ciphertext, tag = cipher.encrypt_and_digest(plain_text.encode('utf-8'))
    
    # The nonce is a unique value required for GCM mode, stored to be used for decryption.
    nonce = cipher.nonce

    print(f"Encrypted Ciphertext: {ciphertext.hex()}")
    print(f"Authentication Tag: {tag.hex()}")
    print(f"Nonce: {nonce.hex()}\n")

    # --- Decryption ---
    print("--> Decrypting the ciphertext with the same key...")
    
    # Create a new cipher object for decryption with the same key and nonce.
    decipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    
    # Decrypt and verify the data. If the tag is incorrect, it will raise an error.
    decrypted_text = decipher.decrypt_and_verify(ciphertext, tag)
    
    print(f"Decrypted Text: '{decrypted_text.decode('utf-8')}'")
    print("\n✅ Success! The decrypted text matches the original. This shows encryption is REVERSIBLE.\n")


def demonstrate_hashing(plain_text):
    """
    Demonstrates hashing using SHA-256.
    Hashing is a one-way function. You cannot get the original text back from the hash.
    """
    print("--- 2. Hashing (SHA-256) Demonstration ---")
    print(f"Original Text: '{plain_text}'\n")

    # Create a new SHA-256 hash object.
    hasher = hashlib.sha256()
    
    # Update the hasher with the bytes of the plain text.
    hasher.update(plain_text.encode('utf-8'))
    
    # Get the hexadecimal representation of the hash digest.
    hash_digest = hasher.hexdigest()

    print(f"SHA-256 Hash Digest: {hash_digest}")
    print("\n✅ Note: This is a fixed-length output. It's impossible to get the original text back from this hash. This shows hashing is IRREVERSIBLE.\n")


if __name__ == "__main__":
    my_secret_message = "Secure Application Development is important."
    
    demonstrate_symmetric_encryption(my_secret_message)
    print("="*60)
    demonstrate_hashing(my_secret_message)
