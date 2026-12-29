# Understanding Python Errors

## What is a traceback?

A traceback shows the sequence of function calls that led
to an exception. It helps you identify where a program
failed and why.

## Reading a real project traceback

<!-- Paste actual traceback here -->

### Line-by-line explanation

Explain the file path, line number, function call,
source code and final exception message.

## Common Python exceptions

### ImportError

Explain why imports fail and how to troubleshoot them.

### NameError

Explain undefined variables and incorrect names.

### AssertionError

Explain failed assertions and how to inspect them.

### ValueError

Explain invalid values and how to validate input.

## Debugging checklist

1. Read the final exception message.
2. Find the relevant project file.
3. Inspect the failing line.
4. Check the supplied inputs.
5. Reproduce the failure.
6. Run pytest after fixing it.