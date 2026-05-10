# main.py

import logging
from datetime import datetime

from des_round import des_one_round
from key import get_subkey


# -----------------------------
# Logging configuration
# -----------------------------
def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("results/trace.txt", mode="w")
        ]
    )


# -----------------------------
# File reader
# -----------------------------
def read_file(path: str) -> str:
    with open(path, "r") as f:
        return f.read().strip()


# -----------------------------
# File writer
# -----------------------------
def write_file(path: str, content: str):
    with open(path, "w") as f:
        f.write(content)


# -----------------------------
# Validate plaintext
# -----------------------------
def validate_plaintext(pt: str):
    if len(pt) != 64:
        raise ValueError("Plaintext must be exactly 64-bit binary string")
    if any(b not in "01" for b in pt):
        raise ValueError("Plaintext must contain only 0 and 1")


# -----------------------------
# Main execution
# -----------------------------
def main():
    setup_logger()

    logging.info("DES One-Round Encryption Started")

    try:
        # -------------------------
        # Load inputs
        # -------------------------
        plaintext = read_file("data/plaintext.txt")
        subkey = get_subkey("data/subkey.txt")

        validate_plaintext(plaintext)

        logging.info(f"Plaintext loaded: {plaintext}")
        logging.info(f"Subkey loaded: {subkey}")

        # -------------------------
        # Encrypt
        # -------------------------
        ciphertext = des_one_round(
            plaintext=plaintext,
            subkey=subkey,
            trace=True
        )

        # -------------------------
        # Save output
        # -------------------------
        write_file("results/output.txt", ciphertext)

        logging.info(f"Ciphertext generated: {ciphertext}")
        logging.info("DES One-Round Completed Successfully")

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
        raise


# -----------------------------
# Entry point
# -----------------------------
if __name__ == "__main__":
    main()