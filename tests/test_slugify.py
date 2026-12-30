import pytest

from slugkit import slugify


def test_basic_punctuation_and_case():
    assert slugify("Hello, World!") == "hello-world"


def test_accents_and_spaces():
    assert slugify("  Café   au lait  ") == "cafe-au-lait"


def test_max_length_never_ends_in_hyphen():
    result = slugify("a" * 200, max_length=50)
    assert len(result) <= 50
    assert not result.endswith("-")


def test_max_length_cut_on_hyphen_is_stripped():
    result = slugify("ab " * 100, max_length=51)
    assert len(result) <= 51
    assert not result.endswith("-")
    assert result.startswith("ab-ab")


def test_empty_and_punctuation_only():
    assert slugify("") == ""
    assert slugify("!!!") == ""


def test_no_limit_by_default():
    assert len(slugify("a" * 500)) == 500
    assert len(slugify("a" * 500, max_length=None)) == 500


@pytest.mark.parametrize("value", [0, -1])
def test_max_length_below_one_raises(value):
    with pytest.raises(ValueError):
        slugify("abc", max_length=value)


def test_separator_option():
    assert slugify("Hello World", separator="_") == "hello_world"


def test_default_separator_is_hyphen():
    assert slugify("Hello World") == "hello-world"


def test_separator_not_at_either_end_and_runs_collapse():
    assert slugify("  Hello,, World!  ", separator="_") == "hello_world"


def test_separator_cut_never_ends_in_separator():
    result = slugify("ab " * 100, max_length=51, separator="_")
    assert len(result) <= 51
    assert not result.endswith("_")
    assert result.startswith("ab_ab")


@pytest.mark.parametrize("value", [0, -1])
def test_max_length_below_one_raises_with_separator(value):
    with pytest.raises(ValueError):
        slugify("abc", max_length=value, separator="_")


def test_non_ascii_without_ascii_form_is_dropped():
    assert slugify("日本 abc") == "abc"


def test_underscores_break_words_and_digits_are_kept():
    assert slugify("snake_case 2") == "snake-case-2"


def test_repeated_punctuation_gives_single_hyphen():
    assert slugify("a --- ,, b") == "a-b"
