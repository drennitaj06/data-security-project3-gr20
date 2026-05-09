from permutations import permute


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