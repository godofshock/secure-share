from crypto.crypto_utils import *
from server.server import save_file

def upload_file(filepath, public_key):
    with open(filepath, "rb") as f:
        data = f.read()

    sym_key = generate_symmetric_key()
    encrypted_data = encrypt_file(data, sym_key)
    encrypted_key = encrypt_key(sym_key, public_key)

    filename = filepath.split("/")[-1]

    save_file(filename, encrypted_data)

    return encrypted_key
