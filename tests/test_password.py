import pytest
import string
from fixit.password import generate

def test_password_guarantees_all_selected_types():
    # Loop 500 times to verify consistency across random outputs
    for _ in range(500):
        pwd = generate(length=8, use_digits=True, use_symbols=True)

        assert len(pwd) == 8
        assert any(c in string.ascii_letters for c in pwd), f"Password '{pwd}' missing letter"
        assert any(c in string.digits for c in pwd), f"Password '{pwd}' missing digit"
        assert any(c in string.punctuation for c in pwd), f"Password '{pwd}' missing symbol"

def test_password_letters_only_when_digits_and_symbols_off():
    pwd = generate(length=300, use_digits=False, use_symbols=False)

    assert len(pwd) == 300
    assert all(c in string.ascii_letters for c in pwd)


def test_password_letters_and_digits_only_when_symbols_off():
    pwd = generate(length=300, use_digits=True, use_symbols=False)

    assert len(pwd) == 300
    assert all(c in string.ascii_letters + string.digits for c in pwd)


def test_password_length_too_short_raises_value_error():
    # 3 required types (letters, digits, symbols) -> minimum length is 3
    with pytest.raises(ValueError):
        generate(length=2, use_digits=True, use_symbols=True)

    # 2 required types (letters, digits) -> minimum length is 2
    with pytest.raises(ValueError):
        generate(length=1, use_digits=True, use_symbols=False)


def test_generate_returns_str():
    assert isinstance(generate(length=16), str)


def test_generated_passwords_are_not_all_equal():
    passwords = {generate(length=16) for _ in range(50)}

    assert len(passwords) > 1

def test_exclude_ambiguous():
    password = generate(length=500, exclude_ambiguous=True)
    for char in "0Oo1lI":
        assert char not in password


def test_password_never_contains_whitespace_with_symbols():
    password = generate(length=500, use_digits=True, use_symbols=True)
    assert len(password) == 500
    assert not any(c.isspace() for c in password)


def test_password_never_contains_whitespace_without_symbols():
    password = generate(length=500, use_digits=True, use_symbols=False)
    assert len(password) == 500
    assert not any(c.isspace() for c in password)

