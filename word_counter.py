import sys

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

def main():
    if len(sys.argv) != 3:
        print("Usage: python word_counter.py input.txt output.txt")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    text = read_file(input_file)
    word_counts = count_words(text)
    top_words = get_top_words(word_counts)
    write_result(output_file, top_words)

if __name__ == "__main__":
    main()