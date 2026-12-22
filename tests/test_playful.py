import pytest

from fixit.cli import main
from fixit.playful import pig_latin


def test_pig_latin_normal_input():
    assert pig_latin("pig latin") == "igpay atinlay"


def test_pig_latin_vowel_start_and_consonant_cluster():
    assert pig_latin("apple string") == "appleway ingstray"


def test_pig_latin_output_is_lower_case():
    assert pig_latin("HELLO World") == "ellohay orldway"


def test_pig_latin_word_with_no_vowel():
    assert pig_latin("rhythm") == "rhythmay"


@pytest.mark.parametrize("value", ["", "   ", None, 42])
def test_pig_latin_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        pig_latin(value)


def test_cli_pig_latin_normal_input(capsys):
    result = main(["pig-latin", "pig latin"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "igpay atinlay"


def test_cli_pig_latin_empty_input_fails(capsys):
    result = main(["pig-latin", ""])

    assert result == 1
    assert "non-empty string" in capsys.readouterr().err
