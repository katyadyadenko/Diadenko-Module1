from collections import Counter

import pytest

from word_counter import (
    count_words,
    get_top_words,
    read_file,
    write_result,
)


@pytest.fixture
def sample_text():
    return "Python python code test code"


@pytest.fixture
def sample_counter():
    return Counter({
        "python": 2,
        "code": 2,
        "test": 1,
    })


def test_count_words_with_fixture(sample_text):
    result = count_words(sample_text)

    assert result["python"] == 2
    assert result["code"] == 2
    assert result["test"] == 1


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Hello hello world", Counter({"hello": 2, "world": 1})),
        ("Cat dog cat", Counter({"cat": 2, "dog": 1})),
        ("One two three", Counter({"one": 1, "two": 1, "three": 1})),
    ],
)
def test_count_words_parametrized(text, expected):
    result = count_words(text)

    assert result == expected


def test_get_top_words(sample_counter):
    result = get_top_words(sample_counter, 2)

    assert result == [
        ("python", 2),
        ("code", 2),
    ]


def test_read_file(tmp_path):
    file_path = tmp_path / "input.txt"
    file_path.write_text("hello world", encoding="utf-8")

    result = read_file(file_path)

    assert result == "hello world"


def test_write_result(tmp_path):
    file_path = tmp_path / "output.txt"
    data = [
        ("python", 3),
        ("code", 2),
    ]

    write_result(file_path, data)

    assert file_path.read_text(encoding="utf-8") == "python-3\ncode-2\n"


def test_count_words_empty_text():
    result = count_words("")

    assert result == Counter()


def test_count_words_single_word():
    result = count_words("python python python")

    assert result["python"] == 3


def test_get_top_words_less_than_ten():
    counter = Counter({
        "a": 3,
        "b": 2,
    })

    result = get_top_words(counter)

    assert len(result) == 2