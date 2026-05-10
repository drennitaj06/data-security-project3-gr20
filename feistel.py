from permutations import permute
from sbox import SBOXES



# -----------------------------
# Expansion (E-box)
# -----------------------------
E_TABLE = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1
]


def expand(right: str) -> str:
    """
    Expands 32-bit R to 48-bit using E-box
    """
    return permute(right, E_TABLE)


# -----------------------------
# XOR operation
# -----------------------------
def xor(bits1: str, bits2: str) -> str:
    """
    XOR between two binary strings
    """
    return ''.join(
        '0' if b1 == b2 else '1'
        for b1, b2 in zip(bits1, bits2)
    )
    
    
# -----------------------------
# S-box substitution
# -----------------------------
def sbox_substitution(bits48: str) -> str:
    """
    Converts 48-bit input into 32-bit output using 8 S-boxes
    """
    output = ""

    for i in range(8):
        block = bits48[i * 6:(i + 1) * 6]

        row = int(block[0] + block[5], 2)
        col = int(block[1:5], 2)

        sbox_value = SBOXES[i][row][col]

        output += format(sbox_value, '04b')

    return output
# -----------------------------
# P permutation
# -----------------------------
P_TABLE = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25
]


def p_permutation(block: str) -> str:
    """
    Applies P-box permutation to 32-bit block
    """
    return permute(block, P_TABLE)

# -----------------------------
# Feistel function f(R, K)
# -----------------------------
def feistel_function(right: str, subkey: str) -> str:
    """
    DES Feistel function:
    E(R) -> XOR -> S-box -> P-box
    """

    expanded = expand(right)
    xored = xor(expanded, subkey)
    substituted = sbox_substitution(xored)
    permuted = p_permutation(substituted)

    return permuted