## A standalone argparse example

Create a file called `greet.py`:

```python
import argparse

parser = argparse.ArgumentParser(
    description="Greet a person"
)

parser.add_argument(
    "name",
    help="Name of the person"
)

parser.add_argument(
    "--uppercase",
    action="store_true",
    help="Print the greeting in uppercase"
)

args = parser.parse_args()

message = f"Hello, {args.name}!"

if args.uppercase:
    message = message.upper()

print(message)
```

Run it:

```bash
python greet.py Piyush
python greet.py Piyush --uppercase
python greet.py --help
```

Expected greeting:

```text
Hello, Piyush!
HELLO, PIYUSH!
```