"""Celsius to Fahrenheit table"""

def celsius_to_fahrenheit_table (Cstart:float,Cend:float,step:int) -> str:

    step = max(1, abs(step))
    result = []

    current = Cstart

    if Cstart <= Cend:
        while current <= Cend:
            F = (current * 1.8) + 32
            result.append(f"{current:g}C = {F:.2f}F")
            current += step

    else:
        while current >= Cend:
            F = (current * 1.8) + 32
            result.append(f"{current:g}C = {F:.2f}F")
            current -= step

    return " , ".join(result)
