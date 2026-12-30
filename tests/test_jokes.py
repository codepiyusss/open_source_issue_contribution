import random

from fixit.jokes import JOKES, get_random_joke


def test_jokes_contains_at_least_fifteen_jokes():
    assert len(JOKES) >= 15, "There should be at least 15 jokes in the JOKES list."

def test_jokes_are_not_empty():
    assert all(joke.strip() for joke in JOKES), "All jokes should be non-empty strings."

def test_get_random_joke_returns_valid_joke():
    assert get_random_joke() in JOKES, "get_random_joke should return a joke from the JOKES list."

def test_get_random_joke_uses_injected_rng():
    expected = random.Random(42).choice(JOKES)
    assert get_random_joke(rng=random.Random(42)) == expected, "get_random_joke should use the injected random number generator."
    