def indian_format(number):
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValueError("Only integers are allowed")

    sign = "-" if number < 0 else ""
    number = str(abs(number))

    if len(number) <= 3:
        return sign + number

    last_three = number[-3:]
    remaining = number[:-3]

    groups = []

    while remaining:
        groups.append(remaining[-2:])
        remaining = remaining[:-2]

    result = ",".join(reversed(groups)) + "," + last_three

    return sign + result