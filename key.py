# key.py

import os


# -----------------------------
# Load subkey from file
# -----------------------------
def load_subkey(file_path: str = "data/subkey.txt") -> str:
    """
    Loads a 48-bit subkey from file.
    File should contain only a binary string (0s and 1s).
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Subkey file not found: {file_path}")

    with open(file_path, "r") as f:
        subkey = f.read().strip()

    return subkey


# -----------------------------
# Validate subkey
# -----------------------------
def validate_subkey(subkey: str) -> bool:
    """
    Ensures subkey is valid 48-bit binary string
    """

    if len(subkey) != 48:
        return False

    if any(bit not in "01" for bit in subkey):
        return False

    return True


# -----------------------------
# Get safe subkey (used in DES)
# -----------------------------
def get_subkey(file_path: str = "data/subkey.txt") -> str:
    """
    Loads and validates subkey.
    Raises error if invalid.
    """

    subkey = load_subkey(file_path)

    if not validate_subkey(subkey):
        raise ValueError(
            "Invalid subkey! Must be exactly 48-bit binary string."
        )

    return subkey


# -----------------------------
# (Optional) Debug helper
# -----------------------------
def print_subkey(subkey: str):
    """
    Prints subkey in readable format
    """
    print(f"[SUBKEY] {subkey}")