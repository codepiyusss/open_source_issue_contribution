import io
import json
import logging

import pytest

from fixit.cli import build_parser, main
from fixit.jokes import JOKES


def test_box_command(capsys):
    result = main(["box", "Hello"])

    assert result == 0
    assert capsys.readouterr().out == (
        "+-------+\n"
        "| Hello |\n"
        "+-------+\n"
    )


def test_box_command_empty_text(capsys):
    result = main(["box", ""])

    assert result == 0
    assert capsys.readouterr().out == (
        "+--+\n"
        "|  |\n"
        "+--+\n"
    )


def test_box_command_unicode(capsys):
    result = main(["box", "Hi \U0001F60A"])

    assert result == 0
    assert capsys.readouterr().out == (
        "+-------+\n"
        "| Hi \U0001F60A |\n"
        "+-------+\n"
    )


@pytest.mark.parametrize(
    ("text", "error"),
    [
        ("Hello\nWorld", "text must be a single line"),
        ("Hello\tWorld", "text contains non-printable characters"),
    ],
)
def test_box_command_invalid_input(capsys, text, error):
    result = main(["box", text])

    assert result == 1
    assert error in capsys.readouterr().err


def test_password_excludes_ambiguous_characters(capsys):
    result = main(["password", "--length", "500", "--exclude-ambiguous", "--symbols"])
    password = capsys.readouterr().out.rstrip("\n")

    assert result == 0
    assert len(password) == 500
    assert set(password).isdisjoint("0Oo1lI")


def test_version(capsys):
    try:
        main(["--version"])
    except SystemExit:
        pass
    assert "fixit" in capsys.readouterr().out


def test_palindrome_command(capsys):
    result = main(["palindrome", "level"])
    assert result == 0
    assert capsys.readouterr().out == "True\n"


def test_palindrome_false_output_has_no_extra_whitespace(capsys):
    result = main(["palindrome", "hello"])
    assert result == 0
    assert capsys.readouterr().out == "False\n"


def test_reverse_command(capsys):
    result = main(["reverse", "hello world"])
    assert result == 0
    assert capsys.readouterr().out == "world hello\n"

@pytest.mark.parametrize(
    ("number", "expected"),
    [("29", "29 is prime"), ("1", "1 is not prime")],
)
def test_prime_command(capsys, number, expected):
    result = main(["prime", number])

    assert result == 0
    assert capsys.readouterr().out.strip() == expected

@pytest.mark.parametrize(
    ("style", "expected"),
    [
        ("snake", "hello_world"),
        ("kebab", "hello-world"),
        ("camel", "helloWorld"),
        ("pascal", "HelloWorld"),
    ],
)
def test_case_command(capsys, style, expected):
    result = main(["case", style, "Hello World"])

    assert result == 0
    assert capsys.readouterr().out.strip() == expected

def test_case_command_mixed_separators(capsys):
    result = main(["case", "camel", "HELLO_world-example"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "helloWorldExample"

def test_case_command_invalid_style():
    with pytest.raises(SystemExit):
        main(["case", "random", "Hello World"])

def test_wc_file_option(tmp_path, capsys):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("hello world\nhow are you", encoding="utf-8")

    result = main(["wc", "--file", str(file_path)])

    assert result == 0
    assert capsys.readouterr().out.strip() == "words=5 lines=2 chars=23"


def test_wc_file_not_found(capsys):
    result = main(["wc", "--file", "missing_file.txt"])

    assert result == 1
    assert "missing_file.txt" in capsys.readouterr().err

def test_wc_words_flag(capsys):
    result = main(["wc", "hello world", "--words"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "words=2"


def test_palindrome_reads_stdin_when_text_is_dash(capsys, monkeypatch):
    monkeypatch.setattr("sys.stdin", io.StringIO("racecar\n"))

    result = main(["palindrome", "-"])

    assert result == 0
    assert capsys.readouterr().out == "True\n"


def test_reverse_reads_stdin_when_text_is_dash(capsys, monkeypatch):
    monkeypatch.setattr("sys.stdin", io.StringIO("hello world\n"))

    result = main(["reverse", "-"])

    assert result == 0
    assert capsys.readouterr().out == "world hello\n"


def test_wc_lines_flag(capsys):
    result = main(["wc", "one\ntwo\nthree", "--lines"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "lines=3"


def test_wc_chars_flag(capsys):
    result = main(["wc", "hello world", "--chars"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "chars=11"


def test_wc_multiple_flags_keep_fixed_order(capsys):
    result = main(["wc", "hello world", "--chars", "--words"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "words=2 chars=11"


def test_wc_default_prints_all_counts(capsys):
    result = main(["wc", "hello world"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "words=2 lines=1 chars=11"


def test_wc_json_output(capsys):
    result = main(["wc", "a b", "--json"])

    captured = capsys.readouterr()
    output = json.loads(captured.out)

    assert result == 0
    assert output == {
        "words": 2,
        "lines": 1,
        "chars": 3,
    }


def test_top_words_command(capsys):
    result = main(["top-words", "Cat dog CAT bird dog.", "--n", "2"])

    assert result == 0
    assert capsys.readouterr().out == "cat: 2\ndog: 2\n"


def test_top_words_command_defaults_to_three(capsys):
    result = main(["top-words", "one two three four"])

    assert result == 0
    assert capsys.readouterr().out == "one: 1\ntwo: 1\nthree: 1\n"


def test_roman_number_to_numeral(capsys):
    result = main(["roman", "1994"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "MCMXCIV"


def test_roman_numeral_to_number(capsys):
    result = main(["roman", "MCMXCIV"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "1994"


def test_roman_out_of_range(capsys):
    result = main(["roman", "4000"])

    assert result == 1
    assert "between 1 and 3999" in capsys.readouterr().err


def test_roman_invalid_numeral(capsys):
    result = main(["roman", "IIII"])

    assert result == 1
    assert "not a valid Roman numeral" in capsys.readouterr().err


def test_calendar_command(capsys):
    result = main(["calendar", "2026", "12"])

    assert result == 0
    assert "December 2026" in capsys.readouterr().out


def test_calendar_invalid_month(capsys):
    result = main(["calendar", "2026", "13"])

    assert result == 1
    assert "month must be between 1 and 12" in capsys.readouterr().err


def test_convert_rounds_to_two_decimals_by_default(capsys):
    result = main(["convert", "100", "f2c"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "37.78"


def test_convert_decimals_option(capsys):
    result = main(["convert", "100", "f2c", "--decimals", "4"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "37.7778"


def test_convert_whole_result_keeps_trailing_zero(capsys):
    result = main(["convert", "100", "c2f"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "212.0"


@pytest.mark.parametrize("value", ["nan", "inf"])
def test_convert_rejects_non_finite_values(value):
    with pytest.raises(SystemExit):
        main(["convert", value, "c2f"])


def test_convert_unknown_kind_is_usage_error(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["convert", "10", "nonsense"])

    assert excinfo.value.code == 2
    assert "invalid choice" in capsys.readouterr().err


@pytest.mark.parametrize("flag", ["--verbose", "-v"])
def test_verbose_flag_logs_command_to_stderr(capsys, flag):
    result = main([flag, "wc", "hello world"])

    captured = capsys.readouterr()

    assert result == 0
    assert captured.out.strip() == "words=2 lines=1 chars=11"
    assert "DEBUG: running command wc" in captured.err


def test_without_verbose_does_not_log_debug(capsys):
    result = main(["wc", "hello world"])

    captured = capsys.readouterr()

    assert result == 0
    assert captured.out.strip() == "words=2 lines=1 chars=11"
    assert "DEBUG" not in captured.err


def test_verbose_preserves_logging_configuration(capsys):
    root = logging.getLogger()
    cli_logger = logging.getLogger("fixit.cli")
    handlers, level = root.handlers[:], root.level
    cli_state = (cli_logger.level, cli_logger.propagate, cli_logger.handlers[:])

    assert main(["--verbose", "wc", "hello"]) == 0
    assert "running command wc" in capsys.readouterr().err
    assert root.handlers == handlers
    assert root.level == level
    assert (cli_logger.level, cli_logger.propagate, cli_logger.handlers) == cli_state

    assert main(["wc", "hello"]) == 0
    assert capsys.readouterr().err == ""


def test_verbose_restores_logging_after_command_error(capsys):
    cli_logger = logging.getLogger("fixit.cli")
    state = (cli_logger.level, cli_logger.propagate, cli_logger.handlers[:])

    assert main(["-v", "wc", "--file", "missing_file.txt"]) == 1
    captured = capsys.readouterr()
    assert "running command wc" in captured.err
    assert "missing_file.txt" in captured.err
    assert (cli_logger.level, cli_logger.propagate, cli_logger.handlers) == state


def test_no_command_shows_error(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main([])

    assert exc_info.value.code == 2

    captured = capsys.readouterr()
    assert "usage" in captured.err.lower()


@pytest.mark.parametrize("flag", ["-v", "--verbose"])
def test_verbose_without_command_shows_usage_error(capsys, flag):
    with pytest.raises(SystemExit) as exc_info:
        main([flag])

    assert exc_info.value.code == 2

    captured = capsys.readouterr()
    assert "usage" in captured.err.lower()
    assert captured.out == ""


def test_no_command_error_goes_to_stderr_only(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main([])

    assert exc_info.value.code == 2

    captured = capsys.readouterr()
    assert "usage:" in captured.err.lower()
    assert captured.out == ""


def test_no_command_usage_message_names_the_program(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main([])

    assert exc_info.value.code == 2

    captured = capsys.readouterr()
    assert "fixit" in captured.err.lower()


def test_unknown_command_shows_usage_error(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["definitely-not-a-command"])

    assert exc_info.value.code == 2

    captured = capsys.readouterr()
    assert "usage" in captured.err.lower()
    assert "Did you mean" not in captured.err
    assert captured.out == ""


@pytest.mark.parametrize("prefix", [[], ["--verbose"]])
def test_mistyped_command_suggests_closest_command(capsys, prefix):
    with pytest.raises(SystemExit) as exc_info:
        main(prefix + ["pallindrome", "level"])

    assert exc_info.value.code == 2
    captured = capsys.readouterr()
    assert "usage:" in captured.err
    assert "invalid choice" in captured.err
    assert "Did you mean palindrome?" in captured.err
    assert captured.out == ""


def test_invalid_argument_choice_does_not_suggest_a_command(capsys):
    with pytest.raises(SystemExit):
        main(["case", "pallindrome", "text"])

    assert "Did you mean" not in capsys.readouterr().err


def test_help_shows_examples(capsys):
    parser = build_parser()

    with pytest.raises(SystemExit) as exc_info:
        parser.parse_args(["--help"])

    assert exc_info.value.code == 0

    captured = capsys.readouterr()
    assert "Examples" in captured.out
    assert "fixit wc" in captured.out


def test_about_prints_version_python_and_repo(capsys):
    import platform

    from fixit import __version__

    result = main(["about"])
    lines = capsys.readouterr().out.splitlines()

    assert result == 0
    assert lines[0] == f"fixit {__version__}"
    assert lines[1] == f"Python {platform.python_version()}"
    assert lines[2].startswith("Repository: https://github.com/")


def test_list_prints_known_commands(capsys):
    result = main(["list"])

    assert result == 0
    out = capsys.readouterr().out
    for name in ("anagram", "palindrome", "wc"):
        assert f"{name}: " in out


def test_list_is_sorted_alphabetically(capsys):
    result = main(["list"])

    assert result == 0
    names = [line.split(":")[0] for line in capsys.readouterr().out.splitlines()]
    assert names == sorted(names)
    assert len(names) >= 10
def test_help_flag_exits_with_code_zero(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["--help"])

    assert exc_info.value.code == 0
    assert "usage:" in capsys.readouterr().out.lower()

def test_short_help_flag_exits_with_code_zero(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["-h"])

    assert exc_info.value.code == 0
    assert "usage:" in capsys.readouterr().out.lower()

def test_version_flag_exits_with_code_zero(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])

    assert exc_info.value.code == 0
    assert "fixit" in capsys.readouterr().out


@pytest.mark.parametrize(
    "args",
    [
        ["palindrome", "level"],
        ["reverse", "a b"],
        ["wc", "hello world"],
        ["roman", "1994"],
        ["prime", "29"],
    ],
)
def test_successful_commands_return_exit_code_zero(args):
    assert main(args) == 0

def test_binary_text_encode_command(capsys):
    result = main(["binary-text", "Hi"])

    assert result == 0
    assert capsys.readouterr().out == "01001000 01101001\n"


def test_binary_text_decode_command(capsys):
    result = main(["binary-text", "01001000 01101001", "--decode"])

    assert result == 0
    assert capsys.readouterr().out == "Hi\n"


def test_binary_text_invalid_binary(capsys):
    result = main(["binary-text", "0100100X", "--decode"])

    assert result == 1
    assert "8-bit groups" in capsys.readouterr().err


def test_json_minify_command(capsys):
    result = main(["json", '{"a": 1}', "--minify"])

    assert result == 0
    assert capsys.readouterr().out == '{"a":1}\n'


def test_json_minify_invalid_input(capsys):
    result = main(["json", "{bad", "--minify"])

    captured = capsys.readouterr()
    assert result == 1
    assert captured.out == ""
    assert "invalid JSON" in captured.err

def test_joke_command(capsys):
    result = main(["joke"])

    assert result == 0
    assert capsys.readouterr().out.strip() in JOKES


def test_scramble_command(capsys):
    result = main(["scramble", "python"])
    output = capsys.readouterr().out.strip()

    assert result == 0
    assert sorted(output) == sorted("python")
    assert output != "python"


def test_scramble_command_invalid_input(capsys):
    result = main(["scramble", "123"])
    captured = capsys.readouterr()

    assert result == 1
    assert captured.out == ""
    assert "letters" in captured.err

def test_prime_factors_command(capsys):
    result = main(["prime-factors", "84"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "2 2 3 7"


def test_prime_factors_command_invalid_input(capsys):
    result = main(["prime-factors", "1"])

    assert result == 1
    assert "at least 2" in capsys.readouterr().err


def test_convert_list_shows_all_conversion_types(capsys):
    result = main(["convert", "--list"])

    assert result == 0
    out = capsys.readouterr().out
    for kind in ("c2f", "f2c", "c2k", "k2c", "km2mi", "mi2km",
                 "kmh2ms", "ms2kmh", "kmh2mph"):
        assert f"{kind}: " in out


def test_convert_without_value_or_kind_is_usage_error(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["convert"])

    assert excinfo.value.code == 2
    assert "required" in capsys.readouterr().err


def test_convert_without_kind_is_usage_error(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["convert", "100"])

    assert excinfo.value.code == 2
    assert "required" in capsys.readouterr().err

def test_ip_check_command(capsys):
    result = main(["ip-check", "192.168.1.1"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "IPv4 private"


def test_ip_check_command_invalid(capsys):
    result = main(["ip-check", "not-an-ip"])

    assert result == 1
    assert "invalid IP address" in capsys.readouterr().err
    
    
def test_subnet_command(capsys):
    result = main(["subnet", "192.168.1.0/24"])

    assert result == 0
    out = capsys.readouterr().out
    assert "network=192.168.1.0" in out
    assert "usable_hosts=254" in out


def test_subnet_command_invalid(capsys):
    result = main(["subnet", "bad"])

    assert result == 1
    assert "invalid CIDR" in capsys.readouterr().err
    
    
def test_quadratic_command(capsys):
    result = main(["quadratic", "1", "-3", "2"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "x1=2.0 x2=1.0"


def test_quadratic_command_zero_a(capsys):
    result = main(["quadratic", "0", "2", "1"])

    assert result == 1
    assert "a must not be 0" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("raw", "path", "expected"),
    [
        ('{"a":{"b":100}}', "a.b", "100\n"),
        ('{"name":"Arun"}', "name", '"Arun"\n'),
        ('{"a":[10,20]}', "a.1", "20\n"),
        ('{"active":true}', "active", "true\n"),
        ('{"value":null}', "value", "null\n"),
    ],
)
def test_json_get_command(capsys, raw, path, expected):
    result = main(["json-get", raw, path])

    assert result == 0
    assert capsys.readouterr().out == expected


def test_json_get_command_missing_path(capsys):
    result = main(["json-get", '{"a":100}', "b"])

    assert result == 1
    assert "Path not found" in capsys.readouterr().err


def test_json_get_command_invalid_json(capsys):
    result = main(["json-get", "invalid json", "a"])

    assert result == 1
    assert "Invalid JSON" in capsys.readouterr().err
