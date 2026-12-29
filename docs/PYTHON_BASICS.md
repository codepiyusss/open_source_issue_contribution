# Python basics for contributors

You do not need to know Python well to contribute here. You need enough
to read a small function, predict what it will return, and change one
thing safely. That usually takes about 15 minutes of reading, plus time
to try the snippets yourself.

Every example below is taken from, or copied in miniature from, code in
this repository. Set the project up first (see
[CONTRIBUTING.md](../CONTRIBUTING.md)), then try each snippet in a
Python session or by running it as a file:

```bash
python
```

or, on systems where `python3` is the command:

```bash
python3
```

Type or paste a snippet, press Enter, and compare the result with the
comment on the right. If you get a different result, you have found
something worth asking about in the issue thread. No question is too
basic.

The seven ideas below cover almost every file in `fixit/`: functions,
strings, lists, `if`, loops, imports, and exceptions.

## 1. Functions: a named block you can reuse

A function is a block of code with a name. You give it inputs, it does
work, and it can hand a result back with `return`. This repository is
mostly small functions like this one from `fixit/wordcount.py`:

```python
def count_words(text: str) -> int:
    """Count the words in the given text."""
    return len(text.split())
```

Reading it piece by piece:

- `def count_words(...)` defines a function named `count_words`.
- `(text: str)` is the input, called a parameter. `text: str` says the
  caller is expected to pass a string. `-> int` says the result is
  expected to be an integer. These hints are labels for readers; they
  do not change what runs.
- The lines under `def` are indented to show they belong to the
  function. Python uses that indentation to group blocks.
- The text in triple quotes is a docstring. Many functions here add
  examples inside it, for example `count_words("hello world")` returns
  `2`. Read the docstring first when you meet a new function.
- `return len(text.split())` hands back the result and ends the call.

Call the function by writing its name with an argument in parentheses:

```python
from fixit.wordcount import count_words

print(count_words("hello world"))  # 2
print(count_words(""))             # 0
```

A parameter can also have a default, so the caller may leave it out.
In `fixit/jsonfmt.py`, `indent` defaults to `2`:

```python
def format_json(raw: str, indent: int = 2) -> str:
    ...
```

Callers can write `format_json(text)` to use `2`, or
`format_json(text, indent=4)` to ask for something else.

Free resource: [Python tutorial, Defining
Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
from the official Python documentation.

## 2. Strings: text you can measure and reshape

A string is text in quotes, single or double. Most tools in this repo
start by taking text apart and putting it back together.

```python
print(len("hello"))                  # 5
print("hello world".split())         # ['hello', 'world']
print("hello\nworld".splitlines())   # ['hello', 'world']
print("Hello World!".lower())        # hello world!
print("hello"[0])                    # h
print("hello"[-1])                   # o
print("level"[::-1])                 # level
```

What to notice:

- `len(...)` counts characters. `count_chars` in `fixit/wordcount.py`
  is just `return len(text)`.
- A method is a function attached to a value, written with a dot:
  `text.split()`, `text.lower()`. Calling a method usually returns a
  new string rather than changing the old one, so you write
  `cleaned = text.lower()` if you need the changed version.
- `split()` breaks text at whitespace into a list (covered next).
  `splitlines()` breaks at line breaks. `\n` inside a string means a
  line break.
- Positions start at `0`, so `[0]` is the first character and `[-1]`
  is the last. `[::-1]` reads a string backwards. That is the trick
  `is_palindrome` uses in `fixit/textutils.py`:
  `return cleaned == cleaned[::-1]`.
- `" ".join(words)` does the reverse of `split()`: it joins a list of
  strings with spaces between them.

```python
words = "hello world".split()
print(" ".join(reversed(words)))  # world hello
```

That last line is the whole idea behind `reverse_words` in
`fixit/textutils.py`, which reverses the order of the words in a text.

Free resource: [Python tutorial, Strings](https://docs.python.org/3/tutorial/introduction.html#tut-strings)
from the official Python documentation.

## 3. Lists: an ordered collection that can grow

A list holds items in order, in square brackets. `split()` returns one,
and many functions here build a list step by step.

```python
words = "hello world".split()
print(words)       # ['hello', 'world']
print(words[0])    # hello, the first item (positions start at 0)
print(words[-1])   # world, the last item
print(len(words))  # 2, how many items there are

words.append("fixit")
print(words)       # ['hello', 'world', 'fixit']
```

`append` adds an item to the end. Building an empty list and appending
is a common pattern. In `fixit/fizzbuzz.py`, the result starts empty
and grows one item per number:

```python
result = []
result.append("Fizz")
result.append("Buzz")
print(result)  # ['Fizz', 'Buzz']
```

So `fizzbuzz(5)` returns the whole list at once:

```python
from fixit.fizzbuzz import fizzbuzz

print(fizzbuzz(5))  # ['1', '2', 'Fizz', '4', 'Buzz']
```

Lists are also used as lookup tables. In `fixit/roman.py`, `_VALUES`
is a list of pairs, from largest to smallest, and the converter walks
it from the top:

```python
_VALUES = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
```

Free resource: [Python tutorial, Lists](https://docs.python.org/3/tutorial/introduction.html#lists)
from the official Python documentation.

## 4. `if`: choose what runs, based on a check

An `if` statement runs its indented block only when a check is true.
`elif` means "otherwise, if this", and `else` means "otherwise".

`fixit/convert.py` rejects impossible temperatures before doing any
maths:

```python
def celsius_to_fahrenheit(c: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit."""
    if c < -273.15:
        raise ValueError("temperature cannot be below absolute zero")
    return c * 9 / 5 + 32

print(celsius_to_fahrenheit(100))  # 212.0
```

In the real file the number `-273.15` is named once at the top as
`ABSOLUTE_ZERO_CELSIUS`, so the check reads
`if c < ABSOLUTE_ZERO_CELSIUS:`. Naming a constant like that, in capitals,
lets readers see what the number means.

Checks compare values. The ones you will see most are `==` (equal),
`!=` (not equal), `<`, `<=`, `>`, and `>=`. Note the difference between
`=` and `==`: one `=` assigns a value to a name, while `==` asks whether
two values are equal. Writing `if number = 3:` is a common first mistake.

In `fixit/fizzbuzz.py`, several checks run in a row. `%` gives the
remainder after division, so `number % 3 == 0` means "divisible by 3":

```python
number = 15
if number % 3 == 0 and number % 5 == 0:
    print("FizzBuzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
    print(number)
# FizzBuzz
```

Only the first matching block runs. The order matters: the combined
check for 3 and 5 has to come before the single ones.

Free resource: [Python tutorial, If
Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
from the official Python documentation.

## 5. Loops: repeat a block for each item, or until a condition stops

A `for` loop runs its block once for each item in a collection.
`fizzbuzz` uses one over a range of numbers:

```python
result = []
for number in range(1, 6):
    result.append(str(number))
print(result)  # ['1', '2', '3', '4', '5']
```

`range(1, 6)` produces `1, 2, 3, 4, 5`. It starts at the first number
and stops before the second one, so `range(1, n + 1)` in the real
function gives every number from `1` to `n` inclusive. On each pass,
`number` takes the next value, and the indented block runs again.

A `for` loop can also unpack each item. If an item is a pair, like the
`(value, symbol)` pairs in `_VALUES` from `fixit/roman.py`, the loop
can split it into two names:

```python
values = [(10, "X"), (5, "V"), (1, "I")]
for value, symbol in values:
    print(value, symbol)
# 10 X
# 5 V
# 1 I
```

A `while` loop repeats while a check stays true. The Roman numeral
helper `_encode` in `fixit/roman.py` uses one to subtract pairs until
the number reaches zero:

```python
number = 19
result = []
for value, symbol in [(10, "X"), (9, "IX"), (5, "V"), (1, "I")]:
    while number >= value:
        result.append(symbol)
        number -= value
print("".join(result))  # XIX
```

`number -= value` means `number = number - value`. That line is what
makes the `while` loop stop: each pass makes `number` smaller. If a
`while` loop never moves toward its stopping condition, it runs
forever, so always check what changes inside it.

Free resource: [Python tutorial, For
Statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
from the official Python documentation.

## 6. Imports: bring in code from another file or from Python itself

An `import` at the top of a file makes names from elsewhere available
in that file. A `.py` file is called a module, and the `fixit/` folder
is a package of modules, so `fixit/wordcount.py` is imported as
`fixit.wordcount`.

```python
import json
from fixit.wordcount import count_words
from fixit.convert import celsius_to_fahrenheit

print(count_words("hello world"))  # 2
print(celsius_to_fahrenheit(0))    # 32.0
print(json.dumps({"words": 2}))    # '{"words": 2}'
```

Two styles appear in this repo:

- `import json` brings in the whole module. You use it with a dot,
  as in `json.loads(...)` and `json.dumps(...)` in
  `fixit/jsonfmt.py`. `json` ships with Python, so it needs no install.
- `from fixit.wordcount import count_words` brings in one name, so you
  can call `count_words(...)` directly. The tests use this style, for
  example in `tests/test_wordcount.py`.

`fixit/wordcount.py` itself starts with imports of Python's built-in
modules (`re`, `Counter` from `collections`, and `json`), and
`fixit/password.py` imports `random` and `string` the same way.

If Python reports `ModuleNotFoundError`, the name you asked for does
not exist in this environment. The usual fix here is the setup step in
[CONTRIBUTING.md](../CONTRIBUTING.md): install the project in editable
mode with its dev dependencies, then run your code from the repository
root.

Free resource: [Python tutorial,
Modules](https://docs.python.org/3/tutorial/modules.html) from the
official Python documentation.

## 7. Exceptions: what happens when an input is not allowed

Sometimes a function should refuse its input instead of guessing.
It does that by raising an exception, which stops the function at that
point. In this repo the usual exception for a bad value is
`ValueError`, raised with a message that says what is wrong:

```python
# From fixit/wordcount.py, in top_words
if n < 1:
    raise ValueError("n must be at least 1")
```

So this call does not return a result:

```python
from fixit.wordcount import top_words

top_words("hello", 0)
# ValueError: n must be at least 1
```

A caller who expects trouble can catch the exception with `try` and
`except`. The `try` block runs normally if nothing goes wrong. If that
exception happens, Python jumps to the matching `except` block instead
of crashing:

```python
from fixit.convert import celsius_to_fahrenheit

try:
    celsius_to_fahrenheit(-300)
except ValueError as exc:
    print("ValueError:", exc)
# ValueError: temperature cannot be below absolute zero
```

Writing `as exc` binds the exception object to the name `exc`, and
`print(exc)` shows its message.

Some code catches one exception and raises a clearer one. In
`fixit/jsonfmt.py`, invalid JSON is reported as `ValueError` with the
message `Invalid JSON`:

```python
import json

try:
    data = json.loads('{"name": "fixit"}')
    print(json.dumps(data, indent=2))
except json.JSONDecodeError:
    print("Invalid JSON")
```

Run that snippet with `format_json("not json")` from `fixit/jsonfmt.py`
and you will see the same `ValueError: Invalid JSON`.

Tests check for exceptions using `pytest.raises`. For example,
`tests/test_wordcount.py` contains:

```python
def test_top_words_requires_positive_n():
    with pytest.raises(ValueError, match="at least 1"):
        top_words("hello", 0)
```

That says: this call must raise `ValueError` with a matching message.
See [Testing with pytest](TESTING.md) for how tests work in this repo.

Free resource: [Python tutorial, Errors and
Exceptions](https://docs.python.org/3/tutorial/errors.html) from the
official Python documentation.

## Putting it together: reading a new function

When you meet an unfamiliar function, read it in this order:

1. Read the name and the docstring. The docstring often shows an
   example input and output.
2. List the parameters and any defaults. What can the caller change?
3. Look for `if` checks and `raise` lines. They tell you which inputs
   are refused, and why.
4. Look for loops. Note what each pass adds or subtracts.
5. Read the `return` line last. It is the answer the caller receives.

Then open the matching test file and check your reading against the
`assert` lines. For example, the tests in `tests/test_wordcount.py`
state expected results for empty text, extra spaces, and other edge
cases. If your prediction and the test disagree, ask in the issue
thread before changing anything.

Two quick things to try before your first pull request:

- Predict `fizzbuzz(5)` and `to_roman(1994)` from sections 3 to 5, then
  run them and check.
- Change `celsius_to_fahrenheit(100)` from section 4 to `-300` inside
  a `try` block from section 7, and read the message yourself.

Still stuck? Comment on your issue with what you tried and the exact
error you saw, as described in [Asking for
Help](ASKING_FOR_HELP.md). Every question is welcome, and reading code
is a skill that grows one small function at a time.
