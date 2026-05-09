# des_round.py

from permutations import initial_permutation, final_permutation
from feistel import feistel_function
from key import get_subkey


# -----------------------------
# Split 64-bit block
# -----------------------------
def split_block(block: str):
    """
    Splits 64-bit block into left and right 32-bit halves
    """
    return block[:32], block[32:]


# -----------------------------
# Merge halves
# -----------------------------
def merge_block(left: str, right: str) -> str:
    """
    Combines two 32-bit halves into 64-bit block
    """
    return left + right


# -----------------------------
# DES One Round
# -----------------------------
def des_one_round(plaintext: str, subkey: str = None, trace: bool = False) -> str:
    """
    Performs one round of DES encryption.
    
    :param plaintext: 64-bit binary string
    :param subkey: optional 48-bit key (if None, loaded from file)
    :param trace: prints internal steps if True
    """

    if len(plaintext) != 64:
        raise ValueError("Plaintext must be 64-bit binary string")

    # Load subkey if not provided
    if subkey is None:
        subkey = get_subkey()

    # -----------------------------
    # Step 1: Initial Permutation
    # -----------------------------
    ip = initial_permutation(plaintext)

    L0, R0 = split_block(ip)

    if trace:
        print(f"[IP]  {ip}")
        print(f"[L0]  {L0}")
        print(f"[R0]  {R0}")

    # -----------------------------
    # Step 2: Feistel function
    # -----------------------------
    f_out = feistel_function(R0, subkey)

    # -----------------------------
    # Step 3: XOR + Swap
    # -----------------------------
    L1 = R0
    R1 = ''.join('0' if a == b else '1' for a, b in zip(L0, f_out))

    if trace:
        print(f"[F(R0,K)] {f_out}")
        print(f"[L1]      {L1}")
        print(f"[R1]      {R1}")

    # -----------------------------
    # Step 4: Combine
    # -----------------------------
    pre_output = merge_block(L1, R1)

    # -----------------------------
    # Step 5: Final Permutation
    # -----------------------------
    ciphertext = final_permutation(pre_output)

    if trace:
        print(f"[Pre-FP]  {pre_output}")
        print(f"[Output]  {ciphertext}")

    return ciphertext