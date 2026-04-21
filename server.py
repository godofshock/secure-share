import os
from crypto.crypto_utils import encrypt_file

STORAGE = "storage/"

def save_file(filename, encrypted_data):
    path = os.path.join(STORAGE, filename)
    with open(path, "wb") as f:
        f.write(encrypted_data)

def list_files():
    return os.listdir(STORAGE)
