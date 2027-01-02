import random

QUOTES = [
    ("The unexamined life is not worth living.", "Socrates"),
    ("Well begun is half done.", "Aristotle"),
    ("A journey of a thousand miles begins with a single step.", "Lao Tzu"),
    ("Knowledge is power.", "Francis Bacon"),
    ("To err is human; to forgive, divine.", "Alexander Pope"),
    ("Genius is one percent inspiration and ninety-nine percent perspiration.", "Thomas Edison"),
    ("We are such stuff as dreams are made on.", "William Shakespeare"),
    ("Brevity is the soul of wit.", "William Shakespeare"),
    ("Trust thyself: every heart vibrates to that iron string.", "Ralph Waldo Emerson"),
    ("Nothing great was ever achieved without enthusiasm.", "Ralph Waldo Emerson"),
    ("What is now proved was once only imagined.", "William Blake"),
    ("Fortune favors the bold.", "Virgil"),
    ("While we are postponing, life speeds by.", "Seneca"),
    ("Character is destiny.", "Heraclitus"),
    ("Well done is better than well said.", "Benjamin Franklin"),
    ("Lost time is never found again.", "Benjamin Franklin"),
    ("Chance favors only the prepared mind.", "Louis Pasteur"),
    ("Courage is resistance to fear, mastery of fear, not absence of fear.", "Mark Twain"),
    ("I think, therefore I am.", "René Descartes"),
    ("Waste no more time arguing what a good man should be. Be one.", "Marcus Aurelius"),
    ("If there is no struggle, there is no progress.", "Frederick Douglass"),
    ("No great thing is created suddenly.", "Epictetus"),
]

def random_quote(rng=None):
    rng = rng or random.Random()
    return rng.choice(QUOTES)