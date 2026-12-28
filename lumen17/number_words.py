"""Finds a number that a language model wrote itself, in digits or in words.

The check for digits is complete. The list of words covers English and the main words in German, French and Italian.
Words that mostly mean something else, such as "one", "third" or "double", are not on it.
"""

import re

_WORDS = re.compile(
    r"\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|(?:thir|four|fif|six|seven|eigh|nine)teen"
    r"|(?:twen|thir|for|fif|six|seven|eigh|nine)ty|hundreds?|thousands?|[mb]illions?|trillions?|dozens?"
    r"|per ?cent|half|halved|halves|doubled|tripled|twice"
    r"|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|\w+zehn|\w*(?:zwan|vier|fünf|sech|sieb|acht|neun)zig|dreißig|dreissig|\w*hundert\w*|\w*tausend\w*"
    r"|millionen|milliarden?|prozent|hälfte|verdoppelt|halbiert"
    r"|deux|trois|quatre|cinq|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingts?|trente|quarante"
    r"|cinquante|soixante|mille|milliards?|pour ?cent|moitié|doublé"
    r"|tre|quattro|cinque|sette|otto|nove|dieci|venti|trenta|quaranta|cinquanta|cento|(?:\w*(?:due|tre|quattro|cinque|sei|sette|otto|nove|dieci|venti|cento))?mila|milion[ei]|miliard[oi]"
    r"|per ?cento|metà)\b", re.IGNORECASE)


def own_numbers(text: str) -> list[str]:
    """What is wrong with ``text``, after everything that may hold a digit has been taken out of it."""
    bad = ["it types a figure itself"] if any(ch.isnumeric() for ch in text) else []
    return bad + (["it spells out a number itself"] if _WORDS.search(text) else [])
