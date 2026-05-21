# pip install pycryptodome
#
# Simple Blowfish demo for a school presentation.
# Run: python blowfish_demo.py

import base64
import tkinter as tk
from tkinter import messagebox, scrolledtext

from Crypto.Cipher import Blowfish


# --- Blowfish helpers (ECB mode needs padding to 8-byte blocks) ---

def pad_text(text):
    """Add PKCS7 padding so the message length is a multiple of 8 bytes."""
    data = text.encode("utf-8")
    pad_len = 8 - (len(data) % 8)
    return data + bytes([pad_len] * pad_len)


def unpad_text(data):
    """Remove PKCS7 padding after decryption."""
    pad_len = data[-1]
    return data[:-pad_len].decode("utf-8")


def make_cipher(key_text):
    """Create a Blowfish cipher object in ECB mode."""
    key = key_text.encode("utf-8")
    if len(key) < 4 or len(key) > 56:
        raise ValueError("Key must be between 4 and 56 characters.")
    return Blowfish.new(key, Blowfish.MODE_ECB)


def encrypt_message(message, key_text):
    """Turn plain text into Blowfish ciphertext, then base64 for display."""
    cipher = make_cipher(key_text)
    padded = pad_text(message)
    encrypted_bytes = cipher.encrypt(padded)
    return base64.b64encode(encrypted_bytes).decode("ascii")


def decrypt_message(cipher_b64, key_text):
    """Reverse base64, then Blowfish decrypt, then remove padding."""
    cipher = make_cipher(key_text)
    encrypted_bytes = base64.b64decode(cipher_b64)
    decrypted_bytes = cipher.decrypt(encrypted_bytes)
    return unpad_text(decrypted_bytes)


# --- GUI button actions ---

def on_encrypt():
    """Encrypt the message and show the result."""
    message = message_entry.get()
    key = key_entry.get()
    if not message or not key:
        messagebox.showwarning("Missing input", "Please enter a message and a key.")
        return
    try:
        cipher_text = encrypt_message(message, key)
        encrypted_box.delete("1.0", tk.END)
        encrypted_box.insert(tk.END, cipher_text)
    except ValueError as error:
        messagebox.showerror("Error", str(error))


def on_decrypt():
    """Decrypt the ciphertext in the encrypted box."""
    cipher_text = encrypted_box.get("1.0", tk.END).strip()
    key = key_entry.get()
    if not cipher_text or not key:
        messagebox.showwarning("Missing input", "Please encrypt first (or paste ciphertext) and enter a key.")
        return
    try:
        plain_text = decrypt_message(cipher_text, key)
        decrypted_box.delete("1.0", tk.END)
        decrypted_box.insert(tk.END, plain_text)
    except Exception:
        messagebox.showerror("Error", "Could not decrypt. Check key and ciphertext.")


def on_avalanche():
    """
    Avalanche demo: one small change in the message
    should change almost all of the ciphertext.
    """
    key = key_entry.get() or "demokey"
    word1 = "HELLO"
    word2 = "HELLo"  # only the last letter changed (O -> o)

    cipher1 = encrypt_message(word1, key)
    cipher2 = encrypt_message(word2, key)

    avalanche_box.delete("1.0", tk.END)
    avalanche_box.insert(
        tk.END,
        f"Same key: {key}\n\n"
        f"Message 1: {word1}\n"
        f"Ciphertext 1:\n{cipher1}\n\n"
        f"Message 2: {word2}  (one letter changed)\n"
        f"Ciphertext 2:\n{cipher2}\n\n"
        "Notice: the two ciphertexts look completely different!"
    )


# --- Build the window ---

window = tk.Tk()
window.title("Blowfish Demo - School Presentation")
window.geometry("620x520")

# Message input
tk.Label(window, text="Message (plain text):").pack(anchor="w", padx=10, pady=(10, 0))
message_entry = tk.Entry(window, width=70)
message_entry.pack(padx=10, pady=5)
message_entry.insert(0, "Hello, cryptography class!")

# Key input
tk.Label(window, text="Secret key (4 to 56 characters):").pack(anchor="w", padx=10)
key_entry = tk.Entry(window, width=70, show="*")
key_entry.pack(padx=10, pady=5)
key_entry.insert(0, "mysecretkey")

# Encrypt / Decrypt buttons
button_row = tk.Frame(window)
button_row.pack(pady=8)
tk.Button(button_row, text="Encrypt", width=12, command=on_encrypt).pack(side=tk.LEFT, padx=5)
tk.Button(button_row, text="Decrypt", width=12, command=on_decrypt).pack(side=tk.LEFT, padx=5)
tk.Button(button_row, text="Avalanche Demo", width=14, command=on_avalanche).pack(side=tk.LEFT, padx=5)

# Encrypted output
tk.Label(window, text="Encrypted (Base64):").pack(anchor="w", padx=10)
encrypted_box = scrolledtext.ScrolledText(window, height=4, width=72)
encrypted_box.pack(padx=10, pady=5)

# Decrypted output
tk.Label(window, text="Decrypted (plain text):").pack(anchor="w", padx=10)
decrypted_box = scrolledtext.ScrolledText(window, height=3, width=72)
decrypted_box.pack(padx=10, pady=5)

# Avalanche output
tk.Label(window, text="Avalanche Effect (HELLO vs HELLo):").pack(anchor="w", padx=10)
avalanche_box = scrolledtext.ScrolledText(window, height=10, width=72)
avalanche_box.pack(padx=10, pady=5)

# Start the GUI (this line opens the window and waits for clicks)
window.mainloop()
