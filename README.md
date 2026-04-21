# Secure File Sharing System with End-to-End Encryption

A secure file sharing system that ensures confidentiality and integrity using hybrid cryptography (AES + RSA).

## Features

* End-to-end encryption for file transfers
* Hybrid encryption (AES for data, RSA for key exchange)
* Secure file storage
* Modular client-server architecture

## Architecture

* crypto/ → encryption logic (AES + RSA)
* client/ → handles file encryption and upload
* server/ → stores encrypted files
* storage/ → encrypted file repository

## Security Model

* Files are encrypted before leaving the client
* Symmetric keys are encrypted using RSA
* Server never sees plaintext data

## Tech Stack

* Python
* Cryptography library
* File handling

## Run

```bash id="2p7xg3"
python main.py
```

## Future Improvements

* Secure download with decryption
* Access tokens and expiration links
* Web interface (Flask)
* User authentication
