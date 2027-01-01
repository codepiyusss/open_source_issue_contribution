_NATO = {
    "A": "Alfa",
    "B": "Bravo",
    "C": "Charlie",
    "D": "Delta",
    "E": "Echo",
    "F": "Foxtrot",
    "G": "Golf",
    "H": "Hotel",
    "I": "India",
    "J": "Juliett",
    "K": "Kilo",
    "L": "Lima",
    "M": "Mike",
    "N": "November",
    "O": "Oscar",
    "P": "Papa",
    "Q": "Quebec",
    "R": "Romeo",
    "S": "Sierra",
    "T": "Tango",
    "U": "Uniform",
    "V": "Victor",
    "W": "Whiskey",
    "X": "X-ray",
    "Y": "Yankee",
    "Z": "Zulu",
    "0": "Zero",
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine",
    " ": "/",
}


def nato(text: str) -> str:
    """Spell letters, digits, and spaces with the NATO phonetic alphabet."""
    words = []
    for char in text:
        word = _NATO.get(char.upper())
        if word is None:
            raise ValueError(f"unsupported character: {char!r}")
        words.append(word)
    return " ".join(words)


def leetspeak(text: str) -> str:
    if not isinstance(text,str):
        raise ValueError("Text must be a string")
    result = {"a": "4", "e" : "3", "i":"1", "o":"0", "s":"5","t":"7" }
    final=""
    for ch in text:
        if ch.lower() in result:
            ch=ch.lower()
            ch=result[ch]
        final +=ch
    return final
