def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()
    
from collections import Counter
import re


def count_words(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return Counter(words)