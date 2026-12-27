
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