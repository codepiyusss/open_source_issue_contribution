# Pytest fixtures used in this repo

Many tests here take arguments such as `capsys`, `tmp_path` or
`monkeypatch`. These are built-in pytest **fixtures**: name one as a
parameter of your test function and pytest passes it in for you. You
do not need to import anything or call it yourself.

New to testing? Read [Testing with pytest](TESTING.md) first.

## `capsys`: capture printed output

`capsys` captures what your code writes to `stdout` and `stderr`.
Call `capsys.readouterr()` to get the captured text as `.out` and
`.err`. It is the usual way to test what a command prints.

From `tests/test_fizzbuzz.py`:

```python
def test_fizzbuzz_command_prints_lines(capsys):
    code = main(["fizzbuzz", "5"])
    captured = capsys.readouterr()

    assert code == 0
    assert captured.out.splitlines() == ["1", "2", "Fizz", "4", "Buzz"]
    assert captured.err == ""
```

Each call to `readouterr()` returns only the output written since the
previous call.

## `tmp_path`: a temporary directory

`tmp_path` is a [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html)
pointing to a new, empty directory that is unique to the test. Use it
when a test needs to read or write files, so that your real files and
the repository are left alone.

From `tests/test_config.py`:

```python
def test_load_config_reads_password_length(tmp_path):
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 16}}', encoding="utf-8")

    assert load_config(path) == {"password": {"length": 16}}
```

## `monkeypatch`: replace something for one test

`monkeypatch` temporarily changes an attribute, environment variable
or similar, and undoes the change when the test ends. Use it to
control things a test cannot otherwise predict, such as today's date.

From `tests/test_age_cli.py`:

```python
def test_age_command_prints_completed_years(capsys, monkeypatch):
    fixed_date = type(
        "FixedDate",
        (date,),
        {"today": classmethod(lambda cls: cls(2026, 5, 17))},
    )
    monkeypatch.setattr("fixit.dates.date", fixed_date)

    assert main(["age", "2000-05-17"]) == 0
    assert capsys.readouterr().out.strip() == "26"
```

Here `fixed_date` is a subclass of `date` whose `today()` always
returns 17 May 2026, so the expected age never changes. This test
also shows that one test can use several fixtures.

## `pytest.raises` and `pytest.mark.parametrize`

These two are not fixtures, but you will see them next to the
fixtures above. Both need `import pytest`.

### `pytest.raises`: expect an error

The test passes only if the code inside the `with` block raises the
given exception. The optional `match=` argument is a regular
expression that must be found in the error message.

From `tests/test_fizzbuzz.py`:

```python
def test_fizzbuzz_rejects_zero():
    with pytest.raises(ValueError, match="at least 1"):
        fizzbuzz(0)
```

### `pytest.mark.parametrize`: one test, many inputs

This decorator runs the same test once for each value in the list.
Each run is reported separately, so you can see which input failed.

From `tests/test_bintext.py`:

```python
@pytest.mark.parametrize("binary", [
    "0100100",
    "0100100X",
    "01001000 12345678",
])
def test_invalid_binary(binary):
    with pytest.raises(ValueError):
        decode(binary)
```

## Further reading

Official pytest documentation:

- [About fixtures](https://docs.pytest.org/en/stable/explanation/fixtures.html)
- [Capturing output](https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html)
- [Temporary directories](https://docs.pytest.org/en/stable/how-to/tmp_path.html)
- [Monkeypatching](https://docs.pytest.org/en/stable/how-to/monkeypatch.html)
- [Assertions about expected exceptions](https://docs.pytest.org/en/stable/how-to/assert.html#assertions-about-expected-exceptions)
- [Parametrizing tests](https://docs.pytest.org/en/stable/how-to/parametrize.html)
