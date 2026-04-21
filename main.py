from crypto.crypto_utils import *
from client.client import upload_file

# generate keys
private_key, public_key = generate_rsa_keys()

print("[+] Uploading file securely...")
enc_key = upload_file("test.txt", public_key)

print("[+] File uploaded with encryption")
