import logging
from datetime import datetime

from des_round import des_one_round
from key import get_subkey


def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("results/trace.txt", mode="w")
        ]
    )