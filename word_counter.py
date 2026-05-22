def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()
    
from collections import Counter
import re


def count_words(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return Counter(words)

def get_top_words(word_counts, top_n=10):
    return word_counts.most_common(top_n)

def write_result(filename, top_words):
    with open(filename, "w", encoding="utf-8") as file:
        for word, count in top_words:
            file.write(f"{word}-{count}\n")