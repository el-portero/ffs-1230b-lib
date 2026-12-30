import pytest

import slugkit


def test_is_slug_accepts_slug():
    assert slugkit.is_slug("hello-world") is True
    assert slugkit.is_slug("a1") is True


@pytest.mark.parametrize("value", ["Hello World", "", "-a", "a-", "a--b", "a_b"])
def test_is_slug_rejects_non_slugs(value):
    assert slugkit.is_slug(value) is False


def test_is_slug_accepts_slugify_output():
    assert slugkit.is_slug(slugkit.slugify("Hello, World!")) is True


def test_unslugify_title_cases_words():
    assert slugkit.unslugify("hello-world") == "Hello World"


def test_unslugify_keeps_digits_and_drops_empty_parts():
    assert slugkit.unslugify("the-2nd--time-") == "The 2nd Time"
    assert slugkit.unslugify("") == ""


def test_truncate_words_keeps_first_words():
    assert slugkit.truncate_words("one two three four", 2) == "one two"


def test_truncate_words_count_above_word_count():
    assert slugkit.truncate_words("one  two\nthree", 10) == "one two three"


def test_truncate_words_zero_gives_empty():
    assert slugkit.truncate_words("one two", 0) == ""


def test_truncate_words_negative_raises():
    with pytest.raises(ValueError):
        slugkit.truncate_words("one two", -1)
