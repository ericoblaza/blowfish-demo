# Blowfish Encryption Demo

Simple school presentation demo: Blowfish symmetric encryption with a tkinter GUI.

## Requirements

- Python 3
- [pycryptodome](https://pypi.org/project/pycryptodome/)

```bash
pip install pycryptodome
```

## Run

```bash
python blowfish_demo.py
```

## Features

- Encrypt and decrypt text with a secret key
- Blowfish algorithm, ECB mode, Base64 output
- Avalanche effect demo (`HELLO` vs `HELLo`)

## Note

ECB mode is used for teaching simplicity. Real systems often use modes like CBC or GCM.
