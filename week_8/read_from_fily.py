import random
from utils import clean_my_list

def read_data(file_path):

    with open(file_path, "r", encoding="utf-8") as f:
        data = clean_my_list(f.readlines())

    return random.choice(data)