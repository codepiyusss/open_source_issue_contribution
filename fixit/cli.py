"""Command line entry point: `fixit <command>`."""

import argparse
import difflib
import logging
import math
import platform
import random
import sys
import uuid
from collections.abc import Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Optional

from fixit import (
    __version__,
    bases,
    batch,
    bintext,
    boxes,
    calc,
    calendars,
    coin,
    colorize,
    colors,
    convert,
    dates,
    dice,
    doctor,
    equations,
    finance,
    fizzbuzz,
    formatting,
    games,
    hashing,
    health,
    htmltools,
    jokes,
    jsonfmt,
    lorem,
    masking,
    morse,
    network,
    numbers,
    password,
    percent,
    playful,
    primes,
    quotes,
    roman,
    rot13,
    shopping,
    sizes,
    stats,
    strength,
    tables,
    textutils,
    timestamps,
    urls,
    validators,
    versions,
    vowels,
    wordcount,
    words,
    wordtools,
    zodiac,
)
from fixit.completion import bash_completion_script
from fixit.config import load_config
from fixit.dates import days_until, weekday_name

logger = logging.getLogger(__name__)
CONVERSIONS = {
    "c2f": convert.celsius_to_fahrenheit,
    "f2c": convert.fahrenheit_to_celsius,
    "c2k": convert.celsius_to_kelvin,
    "k2c": convert.kelvin_to_celsius,
    "km2mi": convert.km_to_miles,
    "mi2km": convert.miles_to_km,
    "kmh2ms": convert.kmh_to_ms,
    "ms2kmh": convert.ms_to_kmh,
    "kmh2mph": convert.kmh_to_mph,
}

CONVERSION_DESCRIPTIONS = {
    "c2f": "Celsius to Fahrenheit",
    "f2c": "Fahrenheit to Celsius",
    "c2k": "Celsius to Kelvin",
    "k2c": "Kelvin to Celsius",
    "km2mi": "kilometres to miles",
    "mi2km": "miles to kilometres",
    "kmh2ms": "kilometres per hour to metres per second",
    "ms2kmh": "metres per second to kilometres per hour",
    "kmh2mph": "kilometres per hour to miles per hour",
}


def run_wc(args: argparse.Namespace) -> None:
    if args.file is not None:
        try:
            text = args.file.read_text(encoding="utf-8")
        except OSError:
            raise ValueError(f"Error: cannot read file '{args.file}'")
    elif args.text is not None:
        text = args.text
    else:
        raise ValueError("Error: provide text or use --file")

    if not args.json:
        show_all = not (args.words or args.lines or args.chars)
        parts = []
        if show_all or args.words:
            parts.append(f"words={wordcount.count_words(text)}")
        if show_all or args.lines:
            parts.append(f"lines={wordcount.count_lines(text)}")
        if show_all or args.chars:
            parts.append(f"chars={wordcount.count_chars(text)}")
        print(" ".join(parts))
    else:
        print(wordcount.prepare_json(text))


def run_convert(args: argparse.Namespace) -> None:
    if args.list:
        for kind in sorted(CONVERSIONS):
            print(f"{kind}: {CONVERSION_DESCRIPTIONS[kind]}")
        return
    try:
        result = CONVERSIONS[args.kind](args.value)
        print(round(result, args.decimals))
    except KeyError:
        raise ValueError(f"Error: unknown conversion '{args.kind}'")


def run_password(args: argparse.Namespace) -> None:
    print(
        password.generate(
            args.length,
            use_symbols=args.symbols,
            exclude_ambiguous=args.exclude_ambiguous,
        )
    )


def run_strength(args: argparse.Namespace) -> None:
    """Print the strength score and label for a password."""
    score, label = strength.check_strength(args.password)
    print(f"score={score}/5 {label}")


def run_box(args: argparse.Namespace) -> None:
    """Print the given text inside an ASCII box."""
    print(boxes.draw_box(args.text))


def run_uuid(args: argparse.Namespace) -> None:
    for _ in range(args.count):
        print(uuid.uuid4())


def run_zodiac(args: argparse.Namespace) -> None:
    """Print the Western zodiac sign for a birth date."""
    print(zodiac.zodiac_sign(args.date))


def run_percent(args: argparse.Namespace) -> None:
    """Print what percent one number is of another."""
    print(percent.percent_of(args.part, args.whole))


def run_percent_change(args: argparse.Namespace) -> None:
    """Print the percentage change from old to new."""
    result = percent.percent_change(args.old, args.new)
    print(f"{result:+}%")


def run_stats(args: argparse.Namespace) -> None:
    """Print the mean, median and mode of the given numbers."""
    result = stats.describe(args.numbers)
    print(
        f"mean={result['mean']} median={result['median']} "
        f"mode={result['mode']}"
    )


def run_json(args: argparse.Namespace) -> None:
    try:
        print(jsonfmt.format_json(args.raw, minify=args.minify))
    except ValueError as e:
        raise ValueError(f"Error: invalid JSON - {e}")

def run_vowels(args: argparse.Namespace) -> None:
    vowel_count, consonant_count = vowels.count_vowels_consonants(args.text)

    print(f"vowels={vowel_count} consonants={consonant_count}")

def read_text_arg(text: str) -> str:
    """Resolve a text argument, reading from stdin when it is '-'."""
    if text == "-":
        return sys.stdin.read().rstrip("\r\n")
    return text


def run_palindrome(args: argparse.Namespace) -> None:
    print(colorize.colorize_bool(textutils.is_palindrome(read_text_arg(args.text))))


def run_anagram(args: argparse.Namespace) -> None:
    """Print whether the two given words or phrases are anagrams."""
    print(colorize.colorize_bool(textutils.is_anagram(args.first, args.second)))


def run_acronym(args: argparse.Namespace) -> None:
    """Print the acronym built from the first letter of every word."""
    print(wordtools.acronym(args.phrase))


def run_reverse(args: argparse.Namespace) -> None:
    print(textutils.reverse_words(read_text_arg(args.text)))


def run_top_words(args: argparse.Namespace) -> None:
    for word, count in wordcount.top_words(args.text, args.n):
        print(f"{word}: {count}")


def run_slugify(args: argparse.Namespace) -> None:
    print(textutils.slugify(args.text))

def run_case(args: argparse.Namespace) -> None:
    """Convert text into the requested naming convention."""
    print(textutils.convert_case(args.style, args.text))


def run_char_freq(args: argparse.Namespace) -> None:
    """Print how often each letter or digit appears in the text."""
    for char, count in wordtools.character_frequencies(args.text):
        print(f"{char}: {count}")

def run_prime(args: argparse.Namespace) -> None:
    """Check whether a number is prime."""
    number = args.number

    if primes.is_prime(number):
        print(f"{number} is prime")
    else:
        print(f"{number} is not prime")


def run_prime_factors(args: argparse.Namespace) -> None:
    """Print the prime factors of a number, separated by spaces."""
    factors = numbers.prime_factors(args.number)
    print(" ".join(map(str, factors)))
    
    
def run_ip_check(args: argparse.Namespace) -> None:
    """Print the version and kind (private/loopback/public) of an IP."""
    info = network.ip_check(args.address)
    print(f"{info['version']} {info['kind']}")


def run_subnet(args: argparse.Namespace) -> None:
    """Print network, netmask, broadcast and usable hosts for a CIDR."""
    info = network.subnet_info(args.cidr)
    print(f"network={info['network']}")
    print(f"netmask={info['netmask']}")
    print(f"broadcast={info['broadcast']}")
    print(f"usable_hosts={info['usable_hosts']}")


def run_quadratic(args: argparse.Namespace) -> None:
    """Print the roots of a*x^2 + b*x + c = 0 as x1=... x2=..."""
    x1, x2 = equations.solve_quadratic(args.a, args.b, args.c)
    print(f"x1={x1} x2={x2}")


def run_roman(args: argparse.Namespace) -> None:
    value = args.value

    try:
        number = int(value)
    except ValueError:
        try:
            print(roman.from_roman(value))
        except ValueError as exc:
            raise ValueError(str(exc)) from exc
        return

    try:
        print(roman.to_roman(number))
    except ValueError as exc:
        raise ValueError(str(exc)) from exc

def run_add_days(args: argparse.Namespace) -> None:
    """Add or subtract days from a date."""
    print(dates.add_days(args.date, args.days))


def run_semver_compare(args: argparse.Namespace) -> None:
    """Compare two semantic version numbers."""
    print(versions.compare_versions(args.first, args.second))

def run_words(args: argparse.Namespace) -> None:
    """Print a number as words"""
    print(words.number_to_words(args.number))

def run_html_escape(args: argparse.Namespace) -> None:
    """Escape or unescape HTML text."""
    print(htmltools.html_escape(args.text, unescape=args.unescape))

def run_mobile(args: argparse.Namespace) -> None:
    """Validate an Indian mobile number."""
    validators.validate_mobile(args.number)
    print("valid")

def run_isbn(args: argparse.Namespace) -> None:
    """Validate an ISBN-13 number."""
    validators.validate_isbn(args.number)
    print("valid")

def run_email_check(args: argparse.Namespace) -> None:
    """Validate an email address."""
    validators.validate_email(args.email)
    print("valid")


def run_calendar(args: argparse.Namespace) -> None:
    """Print a calendar for one month."""
    print(calendars.month_calendar(args.year, args.month), end="")

def run_pascal(args):
    rows = numbers.pascal_triangle(args.n)

    for row in rows:
        print(" ".join(map(str, row)))

def run_color(args: argparse.Namespace) -> None:
    """Print the hex color as RGB, or the RGB triple as hex."""
    print(colors.convert_color(args.value))


def run_contrast(args: argparse.Namespace) -> None:
    """Print the contrast ratio and normal-text result."""
    ratio = colors.contrast_ratio(args.first, args.second)
    print(f"{ratio:.2f}:1 {'pass' if ratio >= 4.5 else 'fail'}")


def run_rot13(args: argparse.Namespace) -> None:
    """Print the text with every letter shifted by 13 places."""
    print(rot13.rot13(args.text))

def run_playful(args: argparse.Namespace) -> None:
    """Replace letters a, e, i, o, s, and t with 4, 3, 1, 0, 5, and 7, regardless of case. Preserve all other characters."""
    print(playful.leetspeak(args.text))


def run_nato(args: argparse.Namespace) -> None:
    """Spell text with the NATO phonetic alphabet."""
    print(playful.nato(args.text))


def run_scramble(args: argparse.Namespace) -> None:
    """Print a word with its letters scrambled."""
    print(playful.scramble_word(args.word))

def run_leap_year(args: argparse.Namespace) -> None:
    try:
        year = int(args.year)
        result = dates.is_leap_year(year)
        print(colorize.colorize_bool(result))
    except ValueError as exc:
        raise ValueError(f"Invalid year: {args.year}") from exc

def run_lorem(args: argparse.Namespace) -> None:
    print(lorem.generate(args.words))

def run_coin(args: argparse.Namespace) -> None:
    for result in coin.flip(args.count):
        print(result)

def run_eightball(args: argparse.Namespace) -> None:
    result = games.magic_8_ball(args.question)
    print(result)

def run_dice(args: argparse.Namespace) -> None:
    rolls, total = dice.roll_dice(args.notation)
    print(f"rolls: {' '.join(map(str, rolls))}  total: {total}")


def run_rps(args: argparse.Namespace) -> None:
    """Play rock paper scissors against the computer."""
    computer_choice, result = games.play_rock_paper_scissors(
        args.choice, random.Random()
    )
    print(f"You: {args.choice}, Computer: {computer_choice}. {result}")


def run_tictactoe(args: argparse.Namespace) -> None:
    """Check the state of a Tic-Tac-Toe board."""
    result = games.check_tictactoe(args.board)
    print(result)


def run_bmi(args: argparse.Namespace) -> None:
    bmi = health.calculate_bmi(args.kg, args.cm)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    print(f"{bmi:.1f} {category}")

def run_fizzbuzz(args: argparse.Namespace) -> None:
    """Print FizzBuzz values from 1 to n."""
    for item in fizzbuzz.fizzbuzz(args.n):
        print(item)

def run_times_table(args: argparse.Namespace) -> None:
    """Print a multiplication table."""
    for item in tables.multiplication_table(args.number, args.up_to):
        print(item)

def run_base(args: argparse.Namespace) -> None:
    """Print a number in binary, octal and hexadecimal."""
    print(bases.to_bases(args.number))


def run_hash(args: argparse.Namespace) -> None:
    """Print the hex digest of the given text."""
    print(hashing.hash_text(args.text, args.algo))


def run_days_until(args: argparse.Namespace) -> None:
    """Print the number of days until the given date."""
    days = days_until(args.date)
    if days < 0:
        print("This date has already passed.")
    else:
        print(days)


def run_working_days(args: argparse.Namespace) -> None:
    """Print the number of working days between two dates."""
    print(dates.working_days(args.start, args.end))


def run_age(args: argparse.Namespace) -> None:
    """Print the age in completed years for a birth date."""
    print(dates.age_in_years(args.birth))

def run_next_birthday(args: argparse.Namespace) -> None:
    """Print the number of days until the next birthday."""
    # Delegate the calculation to fixit.dates.next_birthday and print the result.
    print(dates.next_birthday(args.birth))

def run_weekday(args: argparse.Namespace) -> None:
    """Print the day of the week for a date."""
    print(weekday_name(args.date))


def run_timestamp(args: argparse.Namespace) -> None:
    """Print a Unix timestamp as a readable UTC date."""
    print(timestamps.format_timestamp(args.timestamp))


def run_gcd(args: argparse.Namespace) -> None:
    """Print the greatest common divisor and least common multiple."""
    divisor, multiple = numbers.gcd_lcm(args.a, args.b)
    print(f"gcd={divisor} lcm={multiple}")


def run_digit_sum(args: argparse.Namespace) -> None:
    """Print the sum of the digits of a number."""
    print(numbers.digit_sum(args.number, root=args.root))


def run_armstrong(args: argparse.Namespace) -> None:
    """Print True if the number is an Armstrong number, otherwise False."""
    print(colorize.colorize_bool(numbers.is_armstrong(args.number)))

def run_fibonacci(args: argparse.Namespace) -> None:
    """Print the first N Fibonacci numbers."""
    result = numbers.fibonacci(args.n)
    print(" ".join(map(str, result)))

def run_factorial(args: argparse.Namespace) -> None:
    """Print the factorial of a non-negative integer."""
    print(numbers.factorial(args.number))

def run_collatz(args: argparse.Namespace) -> None:
    """Print the Collatz sequence of a positive integer."""
    print(" ".join(str(value) for value in numbers.collatz_sequence(args.n)))

def run_divisors(args: argparse.Namespace) -> None:
    """Print all divisors of a positive integer."""
    print(" ".join(str(value) for value in numbers.divisors(args.n)))

def run_morse(args: argparse.Namespace) -> None:
    try:
        if args.decode:
            print(morse.decode(args.text))
        else:
            print(morse.encode(args.text))
    except ValueError as exc:
        raise ValueError(str(exc)) from exc


def run_binary_text(args: argparse.Namespace) -> None:
    """Encode or decode UTF-8 text as binary."""
    if args.decode:
        print(bintext.decode(args.text))
    else:
        print(bintext.encode(args.text))


def run_tip(args: argparse.Namespace) -> None:
    """Print the tip, total and per-person share for a bill."""
    result = shopping.split_bill(args.amount, args.percent, args.people)
    print(
        f"tip={result['tip']} total={result['total']} "
        f"per_person={result['per_person']}"
    )


def run_gst(args: argparse.Namespace) -> None:
    """Print the GST and total for an amount."""
    result = shopping.calculate_gst(args.amount, args.rate, args.inclusive)
    print(f"gst={result['gst']} total={result['total']}")


def run_bytes(args: argparse.Namespace) -> None:
    """Print a byte count as a human-friendly size."""
    print(sizes.format_size(args.size))


def run_interest(args: argparse.Namespace) -> None:
    """Print the interest and total for a deposit or loan."""
    result = finance.calculate_interest(
        args.principal, args.rate, args.years, args.compound
    )
    print(f"interest={result['interest']} total={result['total']}")


def run_inflation(args: argparse.Namespace) -> None:
    """Print the future cost after inflation."""
    result = finance.calculate_future_cost(
        args.amount, args.rate, args.years
    )
    print(result)


def run_emi(args: argparse.Namespace) -> None:
    """Print the monthly loan EMI."""
    emi = finance.calculate_emi(args.principal, args.rate, args.years)
    print(f"emi={emi}")


def run_sip(args: argparse.Namespace) -> None:
    """Print the invested amount, estimated value and gain for a SIP."""
    result = finance.calculate_sip(args.amount, args.rate, args.years)
    print(
        f"invested={result['invested']:.2f} "
        f"value={result['value']:.2f} "
        f"gain={result['gain']:.2f}"
    )


def run_fd(args: argparse.Namespace) -> None:
    """Print the maturity amount and interest earned on a fixed deposit."""
    result = finance.calculate_fd(args.principal, args.rate, args.years)
    print(
        f"maturity={result['maturity']:.2f} "
        f"interest={result['interest']:.2f}"
    )


def run_discount(args: argparse.Namespace) -> None:
    """Print the final price and the amount saved after a discount."""
    result = shopping.apply_discount(args.price, args.discount)
    print(f"final={result['final']} saved={result['saved']}")

def run_fuel_cost(args: argparse.Namespace) -> None:
    """Print the fuel required and estimated fuel cost."""
    result = shopping.calculate_fuel_cost(
        args.distance, args.mileage, args.price
    )
    print(f"liters={result['liters']} cost={result['cost']}")
def run_url_encode(args: argparse.Namespace) -> None:
    """Print the text percent-encoded for use in a URL."""
    print(urls.url_encode(args.text))


def run_url_decode(args: argparse.Namespace) -> None:
    """Print the text decoded from percent-encoding."""
    print(urls.url_decode(args.text))

def run_indian_format(args:argparse.Namespace) -> None:
    print(formatting.indian_format(args.number))

def run_table(args: argparse.Namespace) -> None:
    """Print a Celsius to Fahrenheit conversion table."""
    print(tables.celsius_to_fahrenheit_table(args.start,args.end,args.step))

def run_mask_email(args: argparse.Namespace) -> None:
    """Mask an email address."""
    print(masking.mask_email(args.email))


def run_mask_number(args: argparse.Namespace) -> None:
    """Print a number with all but the last four digits masked."""
    print(masking.mask_number(args.number))

def run_joke(args: argparse.Namespace) -> None:
    """Print a random programming joke."""
    print(jokes.get_random_joke())

def run_quote(args: argparse.Namespace) -> None:
    """Print a random quote with its author."""
    text, author = quotes.random_quote()
    print(f'"{text}" - {author}')

def run_calc(args: argparse.Namespace) -> None:
    """Evaluate a mathematical expression."""
    print(calc.calculate(args.expression))

def run_batch_execute(args: argparse.Namespace) -> None:
    """Execute commands in bulk"""
    batch.batch_execution(args.filepath)


COMMAND_DESCRIPTIONS = {
    "tictactoe": "check the state of a Tic-Tac-Toe board",
    "about": "show the fixit version, Python version and repository URL",
    "acronym": "build an acronym from the first letter of every word",
    "age": "calculate age from a birth date",
    "armstrong": "check whether a non-negative integer is an Armstrong number",
    "anagram": "check if two words or phrases are anagrams",
    "base": "show a non-negative integer in binary, octal and hex",
    "binary-text": "encode or decode text as 8-bit UTF-8 binary",
    "bmi": "calculate Body Mass Index",
    "box": "draw an ASCII box around text",
    "vowels": "count vowels and consonants in a text",
    "bytes": "show a byte count in a human-readable unit",
    "calendar": "print a calendar for a month",
    "calc": "evaluate a mathematical expression",
    "case": "convert text between naming conventions",
    "char-freq": "count how often each letter or digit appears",
    "coin": "flip a coin",
    "eightball": "answer a yes/no question using a Magic 8-Ball",
    "completion": "print a shell completion script",
    "collatz": "print the Collatz sequence of a positive integer",
    "divisors": "print all divisors of a positive integer",
    "convert": "convert units",
    "days-until": "count the days until a date",
    "working-days": "count working days between two dates",
    "add-days": "add or subtract days from a date",
    "dice": "roll dice using NdM notation",
    "doctor": "check that fixit is installed correctly",
    "factorial": "calculate the factorial of a non-negative integer",
    "fizzbuzz": "print FizzBuzz sequence up to n",
    "times-table": "print a multiplication table",
    "gcd": "greatest common divisor and least common multiple of two numbers",
    "digit-sum": "add up the digits of a non-negative integer",
    "gst": "calculate GST on an amount",
    "discount": "show the final price after a discount",
    "hash": "print the hash of a text",
    "interest": "calculate simple or compound interest",
    "joke": "print a random programming joke",
    "email-check": "check the basic shape of an email address",
    "emi": "calculate monthly loan EMI",
    "sip": "estimate the value of a monthly investment (SIP)",
    "fd": "calculate fixed deposit maturity and interest",
    "json": "pretty-print JSON",
    "leap-year": "check if a year is a leap year",
    "list": "list every command with a short description",
    "lorem": "generate lorem ipsum text",
    "morse": "encode or decode Morse code",
    "nato": "spell text with the NATO phonetic alphabet",
    "mobile": "validate an Indian mobile number",
    "next-birthday": "count the days until the next birthday",
    "palindrome": "check if text is a palindrome",
    "password": "generate a password",
    "percent": "calculate a percentage of a number",
    "prime": "check whether a number is prime",
    "prime-factors": "print the prime factors of a number",
    "ip-check": "validate an IP address and describe it",
    "subnet": "show details of a network in CIDR notation",
    "quadratic": "solve a quadratic equation a*x^2 + b*x + c = 0",
    "reverse": "reverse the words in a sentence",
    "tip": "split a bill with a tip between people",
    "color": "convert between hex colors and RGB",
    "contrast": "check color contrast for normal text",
    "roman": "convert numbers and Roman numerals",
    "words": "convert a number into words",
    "html-escape": "escape or unescape HTML special characters",
    "rot13": "shift every letter by 13 places",
    "leet":"leetspeak conversion",
    "scramble": "shuffle the letters of a word",
    "slugify": "convert text into a URL-friendly slug",
    "sort-words": "sort the words of a sentence",
    "stats": "calculate the mean, median and mode of numbers",
    "strength": "check the strength of a password",
    "timestamp": "convert a Unix timestamp to a readable UTC date",
    "top-words": "show the most frequent words",
    "temp-table": "print a Celsius to Fahrenheit conversion table",
    "unique": "remove repeated words, keeping the first occurrence",
    "reading-time": "estimate how long text takes to read",
    "uuid": "generate UUIDs",
    "wc": "count words, lines and characters",
    "url-encode": "percent-encode text for use in a URL",
    "url-decode": "decode percent-encoded text",
    "rps": "play rock paper scissors against the computer",
    "wrap": "wrap text to a specified width",
    "isbn": "validate an ISBN-13 number",
    "indian-format":"format a number using the Indian numbering system",
    "longest":"find the longest word in given text",
    "mask-email": "mask an email address for display",
    "mask-number": "mask all but the last four digits of a number",
    "batch_execute" : "executes fixit commands from a .txt file",
    "weekday": "show the day of the week for a date",
    "zodiac": "find the Western zodiac sign for a birth date",
    "quote": "print an inspiring quote with its author",
    "semver-compare": "compare two semantic version numbers",
}


def run_sort_words(args: argparse.Namespace) -> None:
    """Print the words of the text in sorted order."""
    print(wordtools.sort_words(args.text, by_length=args.by_length, reverse=args.reverse))


def run_wrap(args: argparse.Namespace) -> None:
    """Print the text wrapped to the specified width."""
    print(wordtools.wrap_text(args.text, width=args.width))

def run_longest(args: argparse.Namespace) -> None:
    print(wordtools.longest(args.text))

def run_unique(args: argparse.Namespace) -> None:
    """Print the text with repeated words removed."""
    print(wordtools.remove_duplicate_words(args.text))


def run_list(args: argparse.Namespace) -> None:
    """Print every command in alphabetical order with its description."""
    for name in sorted(COMMAND_DESCRIPTIONS):
        print(f"{name}: {COMMAND_DESCRIPTIONS[name]}")


REPO_URL = "https://github.com/codepiyusss/open_source_issue_contribution"


def run_about(args: argparse.Namespace) -> None:
    """Print the fixit version, the Python version and the repository URL."""
    print(f"fixit {__version__}")
    print(f"Python {platform.python_version()}")
    print(f"Repository: {REPO_URL}")


def run_doctor(args: argparse.Namespace) -> None:
    """Print checks for the Python version, package location and PATH."""
    for line in doctor.format_installation(doctor.check_installation()):
        print(line)


def run_reading_time(args: argparse.Namespace) -> None:
    """Print the estimated reading time for text."""
    minutes = wordtools.reading_time(args.text, args.wpm)
    print(f"{minutes} min read")


def run_completion(args: argparse.Namespace) -> None:
    """Print a shell completion script listing every fixit command."""
    subparsers = next(
        action
        for action in build_parser()._actions
        if isinstance(action, argparse._SubParsersAction)
    )
    print(bash_completion_script(list(subparsers.choices)), end="")


COMMAND_TABLE = {
    "wc": run_wc,
    "convert": run_convert,
    "password": run_password,
    "percent": run_percent,
    "percent-change": run_percent_change,
    "stats": run_stats,
    "vowels": run_vowels,
    "strength": run_strength,
    "uuid": run_uuid,
    "inflation": run_inflation,
    "json": run_json,
    "palindrome": run_palindrome,
    "anagram": run_anagram,
    "acronym": run_acronym,
    "reverse": run_reverse,
    "slugify": run_slugify,
    "case": run_case,
    "pascal": run_pascal,
    "char-freq": run_char_freq,
    "top-words": run_top_words,
    "sort-words": run_sort_words,
    "unique": run_unique,
    "reading-time": run_reading_time,
    "roman": run_roman,
    "words": run_words,
    "html-escape": run_html_escape,
    "calendar": run_calendar,
    "color": run_color,
    "contrast": run_contrast,
    "rot13": run_rot13,
    "leet" : run_playful,
    "nato": run_nato,
    "scramble": run_scramble,
    "leap-year": run_leap_year,
    "fibonacci": run_fibonacci,
    "factorial": run_factorial,
    "prime": run_prime,
    "prime-factors": run_prime_factors,
    "ip-check": run_ip_check,
    "subnet": run_subnet,
    "quadratic": run_quadratic,
    "lorem": run_lorem,
    "coin": run_coin,
    "eightball": run_eightball,
    "dice": run_dice,
    "tictactoe": run_tictactoe,
    "binary-text": run_binary_text,
    "bmi": run_bmi,
    "box": run_box,
    "fizzbuzz": run_fizzbuzz,
    "times-table": run_times_table,
    "gcd": run_gcd,
    "digit-sum": run_digit_sum,
    "collatz": run_collatz,
    "divisors": run_divisors,
    "armstrong": run_armstrong,
    "base": run_base,
    "hash": run_hash,
    "days-until": run_days_until,
    "working-days": run_working_days,
    "add-days": run_add_days,
    "age": run_age,
    "next-birthday": run_next_birthday,
    "weekday": run_weekday,
    "timestamp": run_timestamp,
    "morse": run_morse,
    "mobile": run_mobile,
    "email-check": run_email_check,
    "tip": run_tip,
    "gst": run_gst,
    "bytes": run_bytes,
    "interest": run_interest,
    "emi": run_emi,
    "sip": run_sip,
    "fd": run_fd,
    "discount": run_discount,
    "fuel-cost": run_fuel_cost,
    "list": run_list,
    "about": run_about,
    "doctor": run_doctor,
    "completion": run_completion,
    "url-encode": run_url_encode,
    "url-decode": run_url_decode,
    "rps": run_rps,
    "wrap": run_wrap,
    "indian-format":run_indian_format,
    "temp-table": run_table,
    "isbn": run_isbn,
    "longest":run_longest,
    "mask-email": run_mask_email,
    "mask-number": run_mask_number,
    "joke": run_joke,
    "calc": run_calc,
    "batch_execute" : run_batch_execute,
    "zodiac": run_zodiac,
    "quote": run_quote,
    "semver-compare": run_semver_compare,
}

def finite_float(value: str) -> float:
    number = float(value)

    if not math.isfinite(number):
        raise argparse.ArgumentTypeError("value must be a finite number")

    return number

class CommandParser(argparse.ArgumentParser):
    """Suggest a close command when a subcommand name is invalid."""

    def _check_value(self, action, value):
        try:
            super()._check_value(action, value)
        except argparse.ArgumentError as exc:
            if isinstance(action, argparse._SubParsersAction):
                matches = difflib.get_close_matches(value, action.choices, n=1)
                if matches:
                    raise argparse.ArgumentError(
                        action, f"{exc.message}\nDid you mean {matches[0]}?"
                    ) from exc
            raise


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the fixit command-line interface.

    Example:
        parser = build_parser()
        args = parser.parse_args(["wc", "hello world"])
        assert args.command == "wc"
    """
    parser = CommandParser(
        prog="fixit",
        description="A tiny toolbox to practice open source.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
    fixit wc "hello world"
    fixit convert 100 c2f
    fixit password --length 16 --symbols
    fixit roman 42
    fixit prime 17
    """,
    )
    parser.add_argument("--version", action="version", version=f"fixit {__version__}")
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="enable verbose logging",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    tictactoe_parser = sub.add_parser(
        "tictactoe",
        help="check the state of a Tic-Tac-Toe board",
    )

    tictactoe_parser.add_argument(
        "board",
        help="9-character board using X, O, and -",
    )

    box_parser = sub.add_parser(
        "box", help="draw an ASCII box around text"
    )
    box_parser.add_argument("text", help="text to put inside the box")
    vowels_parser = sub.add_parser(
        "vowels",
        help="count vowels and consonants in a text",
    )

    vowels_parser.add_argument(
        "text",
        type=str,
        help="text to analyze",
    )

    wc = sub.add_parser("wc", help="count words, lines and characters")
    wc.add_argument("text", nargs="?")
    wc.add_argument("--file", type=Path, help="read text from a file")
    wc.add_argument("--json", action="store_true", help="output counts as JSON")
    wc.add_argument("--words", action="store_true", help="show only the word count")
    wc.add_argument("--lines", action="store_true", help="show only the line count")
    wc.add_argument("--chars", action="store_true", help="show only the character count")

    cv = sub.add_parser("convert", help="convert units")
    cv.add_argument("value", nargs="?", type=finite_float)
    cv.add_argument("kind", nargs="?", choices=sorted(CONVERSIONS))
    cv.add_argument(
        "--list", action="store_true", help="list all conversion types"
    )
    cv.add_argument(
        "--decimals", type=int, default=2, help="digits after the decimal point (default: 2)"
    )

    pw = sub.add_parser("password", help="generate a password")
    pw.add_argument(
        "--length", type=int, help="password length (default: 12 or configured length)"
    )
    pw.add_argument("--symbols", action="store_true")
    pw.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help="exclude visually similar characters (0, O, o, 1, l, I)",
    )

    pc = sub.add_parser("percent", help="calculate a percentage of a number")
    pc.add_argument("part", type=finite_float, help="percentage to take, such as 15 for 15%%")
    pc.add_argument("whole", type=finite_float, help="number to take the percentage of")

    percent_change_parser = sub.add_parser(
        "percent-change", help="calculate the percentage change between two values"
    )
    percent_change_parser.add_argument("old", type=finite_float, help="original value")
    percent_change_parser.add_argument("new", type=finite_float, help="updated value")

    stats_parser = sub.add_parser(
        "stats", help="calculate the mean, median and mode of numbers"
    )
    stats_parser.add_argument(
        "numbers", nargs="+", type=finite_float, help="numbers to summarize"
    )

    st = sub.add_parser("strength", help="check the strength of a password")
    st.add_argument("password", help="password to check")

    uid = sub.add_parser("uuid", help="generate UUIDs")
    uid.add_argument("--count", type=int, default=1)

    inflation = sub.add_parser("inflation", help="calculate future cost after inflation")
    inflation.add_argument("amount", type=float)
    inflation.add_argument("--rate", type=float, required=True)
    inflation.add_argument("--years", type=float, required=True)

    js = sub.add_parser("json", help="pretty-print JSON")
    js.add_argument("raw")
    js.add_argument(
        "--minify",
        action="store_true",
        help="print compact JSON without indentation or spaces between items",
    )

    pal = sub.add_parser("palindrome", help="check if text is a palindrome")
    pal.add_argument("text")

    ana = sub.add_parser(
        "anagram", help="check if two words or phrases are anagrams"
    )
    ana.add_argument("first", help="first word or phrase")
    ana.add_argument("second", help="second word or phrase")

    acr = sub.add_parser("acronym", help="build an acronym from a phrase")
    acr.add_argument(
        "phrase", help="phrase to shorten, such as 'portable network graphics'"
    )

    rw = sub.add_parser("reverse", help="reverse the words in a sentence")
    rw.add_argument("text")

    sw = sub.add_parser("sort-words", help="sort the words of a sentence")
    sw.add_argument("text")
    sw.add_argument(
        "--by-length", action="store_true", help="sort by word length instead of alphabetically"
    )
    sw.add_argument("--reverse", action="store_true", help="reverse the sort order")

    wr = sub.add_parser("wrap", help="wrap text to a specified width")
    wr.add_argument("text", help="text to wrap")
    wr.add_argument(
        "--width",
        type=int,
        default=40,
        help="maximum line width (default: 40)",
    )

    sg = sub.add_parser("slugify", help="convert text into a URL-friendly slug")
    sg.add_argument("text")

    case_parser = sub.add_parser(
        "case",
         help="convert text between naming conventions"
    )
    case_parser.add_argument(
        "style",
        choices=["snake", "kebab", "camel", "pascal"],
        help="target naming convention"
    )
    case_parser.add_argument("text", help="text to convert")

    cf = sub.add_parser(
        "char-freq", help="count how often each letter or digit appears"
    )
    cf.add_argument("text", help="text to count characters in")

    top = sub.add_parser("top-words", help="show the most frequent words")
    top.add_argument("text")
    top.add_argument(
        "--n", type=int, default=3, help="number of words to show (default: 3)"
    )

    uq = sub.add_parser("unique", help="remove repeated words, keeping the first occurrence")
    uq.add_argument("text")

    rt = sub.add_parser("reading-time", help="estimate how long text takes to read")
    rt.add_argument("text")
    rt.add_argument(
        "--wpm", type=int, default=200,
        help="reading speed in words per minute (default: 200)",
    )

    rom = sub.add_parser("roman", help="convert numbers and Roman numerals")
    rom.add_argument("value")

    words_parser = sub.add_parser(
        "words",
        help="convert a number into words",
    )

    words_parser.add_argument(
        "number",
        type=int,
        help="integer between 0 and 999999",
    )
    html_parser = sub.add_parser(
    "html-escape",
    help="escape or unescape HTML special characters",
    )
    html_parser.add_argument("text", help="text to process")
    html_parser.add_argument(
    "--unescape",
    action="store_true",
    help="decode HTML entities instead of escaping",
   )

    mobile = sub.add_parser("mobile", help="validate an Indian mobile number")
    mobile.add_argument("number", type=str, help="Indian mobile number to validate")

    isbn = sub.add_parser("isbn", help="validate an ISBN-13 number")
    isbn.add_argument("number", type=str, help="ISBN-13 number to validate")

    email_parser = sub.add_parser(
    "email-check",
    help="check the basic shape of an email address",
)
    email_parser.add_argument(
    "email",
    type=str,
    help="email address to validate",
)

    cal = sub.add_parser("calendar", help="print a calendar for a month")
    cal.add_argument("year", type=int, help="year (1-9999)")
    cal.add_argument("month", type=int, help="month (1-12)")

    col = sub.add_parser("color", help="convert between hex colors and RGB")
    col.add_argument(
        "value",
        help="hex color like '#ff8800' or RGB triple like '255,136,0'",
    )

    contrast = sub.add_parser("contrast", help="check color contrast for normal text")
    contrast.add_argument("first", help="first six-digit hex color")
    contrast.add_argument("second", help="second six-digit hex color")

    rot = sub.add_parser("rot13", help="shift every letter by 13 places")
    rot.add_argument("text", help="text to shift")

    leet=sub.add_parser("leet",help="Print text converted to leetspeak")
    leet.add_argument("text", help ="text to convert leetspeak" )

    nato_parser = sub.add_parser(
        "nato", help="spell text with the NATO phonetic alphabet"
    )
    nato_parser.add_argument("text", help="text to spell")

    scramble = sub.add_parser("scramble", help="shuffle the letters of a word")
    scramble.add_argument("word", help="word to scramble")

    ly = sub.add_parser("leap-year", help="check if a year is a leap year")
    ly.add_argument("year")

    prime = sub.add_parser("prime", help="check whether a number is prime")
    prime.add_argument("number", type=int)

    prime_factors = sub.add_parser(
        "prime-factors", help="print the prime factors of a number"
    )
    prime_factors.add_argument(
        "number", type=int, help="integer of at least 2"
    )
    
    ip_check = sub.add_parser(
        "ip-check", help="validate an IP address and describe it"
    )
    ip_check.add_argument("address", help="IP address, e.g. 192.168.1.1")

    subnet = sub.add_parser(
        "subnet", help="show details of a network in CIDR notation"
    )
    subnet.add_argument("cidr", help="network in CIDR notation, e.g. 192.168.1.0/24")

    quadratic = sub.add_parser(
        "quadratic", help="solve a quadratic equation a*x^2 + b*x + c = 0"
    )
    quadratic.add_argument("a", type=finite_float, help="coefficient of x^2")
    quadratic.add_argument("b", type=finite_float, help="coefficient of x")
    quadratic.add_argument("c", type=finite_float, help="constant term")


    digit_sum_parser = sub.add_parser(
        "digit-sum",
        help="add up the digits of a number",
    )

    digit_sum_parser.add_argument(
        "number",
        type=int,
        help="non-negative integer",
    )

    digit_sum_parser.add_argument(
        "--root",
        action="store_true",
        help="repeat the digit sum until one digit remains",
    )


    lorem_parser = sub.add_parser("lorem", help="generate lorem ipsum text")
    lorem_parser.add_argument("--words", type=int, default=20)

    cn = sub.add_parser("coin", help="flip a coin")
    cn.add_argument("--count", type=int, default=1, help="number of flips (default: 1)")

    eb = sub.add_parser("eightball", help="answer a yes/no question")
    eb.add_argument("question", help="the question to ask")

    dice_parser = sub.add_parser("dice", help="roll dice using NdM notation")
    dice_parser.add_argument("notation", help="dice notation, such as 2d6")

    rps_parser = sub.add_parser(
        "rps", help="play rock paper scissors against the computer"
    )
    rps_parser.add_argument(
        "choice",
        choices=games.CHOICES,
        help="your choice: rock, paper, or scissors",
    )

    bmi = sub.add_parser("bmi", help="calculate Body Mass Index")
    bmi.add_argument("--kg", type=finite_float, required=True, help="weight in kilograms")
    bmi.add_argument("--cm", type=finite_float, required=True, help="height in centimeters")

    fb = sub.add_parser("fizzbuzz", help="print FizzBuzz sequence up to n")
    fb.add_argument("n", type=int, help="upper limit (must be at least 1)")
    tt = sub.add_parser("times-table", help="print a multiplication table")
    tt.add_argument("number", type=int, help="number to multiply")
    tt.add_argument(
    "--up-to",
    type=int,
    default=10,
    help="last multiplier (default: 10; must be 1-100)",
   )
    gcd_parser = sub.add_parser(
        "gcd", help="greatest common divisor and least common multiple of two numbers"
    )
    gcd_parser.add_argument("a", type=int, help="first positive integer")
    gcd_parser.add_argument("b", type=int, help="second positive integer")

    armstrong_parser = sub.add_parser(
        "armstrong", help="check whether a non-negative integer is an Armstrong number"
    )
    armstrong_parser.add_argument("number", type=int, help="non-negative integer")
    fibonacci_parser = sub.add_parser(
        "fibonacci",
        help="print the first N Fibonacci numbers",
    )

    fibonacci_parser.add_argument(
        "n",
        type=int,
        help="number of Fibonacci numbers to print (1-1000)",
    )
    factorial_parser = sub.add_parser(
        "factorial", help="calculate the factorial of a non-negative integer"
    )
    factorial_parser.add_argument(
        "number", type=int, help="non-negative integer (0-1000)"
    )
    collatz_parser = sub.add_parser(
        "collatz", help="print the Collatz sequence of a positive integer"
    )
    collatz_parser.add_argument("n", type=int, help="starting positive integer")
    divisors_parser = sub.add_parser(
            "divisors", help="print all divisors of a positive integer"
            )
    divisors_parser.add_argument("n", type=int, help="positive integer")

    base = sub.add_parser(
        "base", help="show a non-negative integer in binary, octal and hex"
    )
    base.add_argument("number", type=int, help="non-negative integer")

    hs = sub.add_parser("hash", help="print the hash of a text")
    hs.add_argument("text", help="text to hash")
    hs.add_argument(
        "--algo",
        choices=hashing.SUPPORTED_ALGORITHMS,
        default="sha256",
        help="hash algorithm (default: sha256)",
    )

    du = sub.add_parser("days-until", help="count the days until a date")
    du.add_argument("date", help="target date in YYYY-MM-DD format")

    working_days_parser = sub.add_parser(
        "working-days", help="count working days between two dates"
    )
    working_days_parser.add_argument("start", help="start date in YYYY-MM-DD format")
    working_days_parser.add_argument("end", help="end date in YYYY-MM-DD format")
    add_days_parser = sub.add_parser("add-days",help="add or subtract days from a date",)
    add_days_parser.add_argument("date", help="date in YYYY-MM-DD format")
    add_days_parser.add_argument("days", type=int, help="number of days to add (negative to subtract)")
    age_parser = sub.add_parser("age", help="calculate age from a birth date")
    age_parser.add_argument("birth", help="birth date in YYYY-MM-DD format")
    # Register the `next-birthday` subcommand matching the `age` command pattern.
    next_birthday_parser = sub.add_parser(
        "next-birthday", help="count the days until the next birthday"
    )
    next_birthday_parser.add_argument("birth", help="birth date in YYYY-MM-DD format")
    weekday_parser = sub.add_parser("weekday", help="show the day of the week for a date")
    weekday_parser.add_argument("date", help="date in YYYY-MM-DD format")
    ts = sub.add_parser(
        "timestamp", help="convert a Unix timestamp to a readable UTC date"
    )
    ts.add_argument("timestamp", type=int, help="Unix timestamp in seconds")

    morse_parser = sub.add_parser("morse", help="Encode or decode Morse code")
    morse_parser.add_argument("text", help="text or Morse code to process")
    morse_parser.add_argument("--decode", action="store_true", help="decode Morse code to text")

    binary_text_parser = sub.add_parser(
        "binary-text", help="Encode or decode UTF-8 text as binary"
    )
    binary_text_parser.add_argument(
        "text", help="text or binary data to process"
    )
    binary_text_parser.add_argument(
        "--decode", action="store_true", help="decode binary into text"
    )
    url_encode_parser = sub.add_parser(
        "url-encode", help="percent-encode text for use in a URL"
    )
    url_encode_parser.add_argument("text", help="text to encode")

    url_decode_parser = sub.add_parser(
        "url-decode", help="decode percent-encoded text"
    )
    url_decode_parser.add_argument("text", help="percent-encoded text to decode")

    tip = sub.add_parser("tip", help="split a bill with a tip between people")
    tip.add_argument("amount", type=finite_float, help="bill amount before tip")
    tip.add_argument("--percent", type=finite_float, default=10, help="tip percentage (default: 10)")
    tip.add_argument("--people", type=int, default=1, help="number of people (default: 1)")

    table = sub.add_parser("temp-table", help="convert Celsius to Fahrenheit")
    table.add_argument("start", type=finite_float)
    table.add_argument("end", type=finite_float)
    table.add_argument("--step", type=int, default=1)

    gst = sub.add_parser("gst", help="calculate GST on an amount")
    gst.add_argument("amount", type=finite_float, help="amount to calculate GST on")
    gst.add_argument(
        "--rate",
        type=finite_float,
        default=18,
        help="GST rate percentage (default: 18)",
    )
    gst.add_argument(
        "--inclusive",
        action="store_true",
        help="treat the amount as already including GST",
    )

    pascal_parser = sub.add_parser(
        "pascal",
        help="Print the first N rows of Pascal's triangle",
    )

    pascal_parser.add_argument(
        "n",
        type=int,
        help="Number of rows (1-30)",
    )

    sz = sub.add_parser("bytes", help="show a byte count in a human-readable unit")
    sz.add_argument("size", type=int, help="number of bytes")

    interest = sub.add_parser(
        "interest", help="calculate simple or compound interest"
    )
    interest.add_argument("principal", type=finite_float, help="starting amount")
    interest.add_argument(
        "--rate", type=finite_float, required=True, help="annual rate in percent"
    )
    interest.add_argument(
        "--years", type=finite_float, required=True, help="number of years"
    )
    interest.add_argument(
        "--compound", action="store_true", help="compound the interest yearly"
    )

    emi = sub.add_parser("emi", help="calculate monthly loan EMI")
    emi.add_argument(
        "--principal", type=finite_float, required=True, help="loan principal"
    )
    emi.add_argument(
        "--rate", type=finite_float, required=True,
        help="annual interest rate in percent"
    )
    emi.add_argument(
        "--years", type=finite_float, required=True,
        help="loan duration in years"
    )

    sip = sub.add_parser("sip", help="estimate the value of a monthly investment (SIP)")
    sip.add_argument("amount", type=finite_float, help="monthly investment amount")
    sip.add_argument(
        "--rate",
        type=finite_float,
        required=True,
        help="expected annual return in percent",
    )
    sip.add_argument(
        "--years",
        type=finite_float,
        required=True,
        help="investment duration in years",
    )

    fd = sub.add_parser("fd", help="calculate fixed deposit maturity and interest")
    fd.add_argument("principal", type=finite_float, help="starting amount")
    fd.add_argument(
        "--rate",
        type=finite_float,
        required=True,
        help="annual interest rate in percent",
    )
    fd.add_argument(
        "--years",
        type=finite_float,
        required=True,
        help="investment duration in years",
    )

    longest_parser = sub.add_parser(
    "longest",help="find the longest word in given text")

    longest_parser.add_argument("text",help="text to analyze")
    discount = sub.add_parser("discount", help="show the final price after a discount")
    discount.add_argument("price", type=finite_float, help="original price (0 or more)")
    discount.add_argument(
        "discount", type=finite_float, help="discount percentage (0-100)"
    )
    fuel_cost = sub.add_parser(
    "fuel-cost",
    help="calculate fuel required and estimated fuel cost",
    )
    fuel_cost.add_argument(
        "distance", type=finite_float, help="travel distance in kilometers"
    )
    fuel_cost.add_argument(
        "--mileage", type=finite_float, required=True,
        help="vehicle mileage in kilometers per liter",
    )
    fuel_cost.add_argument(
        "--price", type=finite_float, required=True,
        help="fuel price per liter",
    )

    sub.add_parser("list", help="list every command with a short description")

    sub.add_parser(
        "about", help="show the fixit version, Python version and repository URL"
    )

    sub.add_parser("doctor", help="check that fixit is installed correctly")

    comp = sub.add_parser("completion", help="print a shell completion script")
    comp.add_argument("shell", choices=["bash"], help="shell to generate a script for")

    indian_parser = sub.add_parser("indian-format",help="format a number using the Indian numbering system")
    indian_parser.add_argument("number",type=int,help="integer to format")

    mask_email_parser = sub.add_parser("mask-email",help="mask an email address for display")
    mask_email_parser.add_argument("email",help="email address to mask")

    mask_number_parser = sub.add_parser(
        "mask-number", help="mask all but the last four digits of a number"
    )
    mask_number_parser.add_argument("number", help="number to mask")

    sub.add_parser("joke", help="print a random programming joke")

    sub.add_parser("quote", help="print an inspiring quote with its author")
    
    calc_parser = sub.add_parser("calc", help="evaluate a mathematical expression")
    calc_parser.add_argument("expression", help="mathematical expression to evaluate")

    batch_execute_parser = sub.add_parser("batch_execute",help="executes fixit commands from a .txt file")
    batch_execute_parser.add_argument("filepath",help="file to execute commands from")

    zodiac_parser = sub.add_parser("zodiac", help="find the Western zodiac sign for a birth date")
    zodiac_parser.add_argument("date", help="birth date in YYYY-MM-DD format")

    semver_parser = sub.add_parser(
        "semver-compare", help="compare two semantic version numbers"
    )
    semver_parser.add_argument("first", help="first version in MAJOR.MINOR.PATCH format")
    semver_parser.add_argument("second", help="second version in MAJOR.MINOR.PATCH format")

    return parser


@contextmanager
def command_logging(verbose: bool):
    """Send verbose CLI messages to stderr without changing root logging."""
    if not verbose:
        yield
        return

    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    previous_level, previous_propagate = logger.level, logger.propagate
    logger.addHandler(handler)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    try:
        yield
    finally:
        logger.removeHandler(handler)
        handler.close()
        logger.setLevel(previous_level)
        logger.propagate = previous_propagate


def main(
    argv: Optional[Sequence[str]] = None, config_path: Optional[Path] = None
) -> int:
    """Run a fixit command and return its exit status.

    Read defaults from config_path or ~/.fixit.json only when needed.

    Example:
        main(["convert", "100", "c2f"]) prints 212.0 and returns 0.
    """
    parser = build_parser()

    if argv is None:
        argv = sys.argv[1:]

    try:
        args = parser.parse_args(argv)
        if args.command is None:
            parser.print_usage(sys.stderr)
            sys.exit(2)

        with command_logging(args.verbose):
            if args.verbose:
                logger.debug("running command %s", args.command)

            if args.command == "shell":
                from fixit.shell import run_shell

                run_shell()
                return 0

            if args.command == "convert" and not args.list and (
                args.value is None or args.kind is None
            ):
                parser.error(
                    "the following arguments are required: value, kind "
                    "(or use --list)"
                )
            if args.command == "password" and args.length is None:
                try:
                    config = load_config(config_path)
                except (TypeError, ValueError) as exc:
                    print(str(exc), file=sys.stderr)
                    return 1

                args.length = config.get("password", {}).get("length", 12)

            COMMAND_TABLE[args.command](args)
            return 0
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
