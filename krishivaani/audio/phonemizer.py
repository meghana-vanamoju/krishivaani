"""Deterministic Telugu grapheme-to-phone conversion for Vachik Spanda.

The Spanda front end is rule based: native Telugu script only, numbers written
as words, no code mixing. This module implements that contract for the phone
inventory published in the model's official tokenizer.json.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from ..config import MAX_TEXT_CHARS

VOWELS = {
    "అ": "a", "ఆ": "aa", "ఇ": "i", "ఈ": "ii", "ఉ": "u", "ఊ": "uu",
    "ఎ": "e", "ఏ": "ee", "ఐ": "ai", "ఒ": "o", "ఓ": "oo", "ఔ": "au",
    "ఋ": "rr", "ౠ": "rrh",
}
SIGNS = {
    "ా": "aa", "ి": "i", "ీ": "ii", "ు": "u", "ూ": "uu",
    "ె": "e", "ే": "ee", "ై": "ai", "ొ": "o", "ో": "oo",
    "ౌ": "au", "ృ": "rx", "ౄ": "rrh",
}
CONSONANTS = {
    "క": "k", "ఖ": "kh", "గ": "g", "ఘ": "gh", "ఙ": "ng",
    "చ": "c", "ఛ": "ch", "జ": "j", "ఝ": "jh", "ఞ": "nj",
    "ట": "tx", "ఠ": "txh", "డ": "dx", "ఢ": "dxh", "ణ": "nx",
    "త": "t", "థ": "th", "ద": "d", "ధ": "dh", "న": "n",
    "ప": "p", "ఫ": "ph", "బ": "b", "భ": "bh", "మ": "m",
    "య": "y", "ర": "r", "ల": "l", "ళ": "lx", "వ": "w",
    "శ": "sh", "ష": "sx", "స": "s", "హ": "h",
}
PUNCTUATION = {",": 4, ".": 5, "?": 6, "!": 7}
SKIP = {"<bos>", "<eos>", "_", ",", ".", "?", "!"}
TELUGU_BLOCK = re.compile(r"[\u0c00-\u0c7f]")
LATIN_OR_DIGIT = re.compile(r"[A-Za-z0-9]")


class TextValidationError(ValueError):
    """Raised when text cannot be pronounced by the selected Vachik model."""


@lru_cache(maxsize=1)
def phone_table(tokenizer_path: str) -> dict[str, int]:
    with Path(tokenizer_path).open(encoding="utf-8") as handle:
        data = json.load(handle)
    if data.get("type") != "vachik-phones":
        raise ValueError("Unsupported Vachik tokenizer type")
    return {phone: index for index, phone in enumerate(data["phones"])}


def validate_text(text: str) -> str:
    """Validate the game's Telugu-only text contract before inference."""
    if not isinstance(text, str) or not text.strip():
        raise TextValidationError("Text must be a non-empty Telugu sentence.")
    if len(text) > MAX_TEXT_CHARS:
        raise TextValidationError(f"Text exceeds {MAX_TEXT_CHARS} characters.")
    if LATIN_OR_DIGIT.search(text):
        raise TextValidationError(
            "Spanda accepts Telugu script only: write numbers as words and avoid Latin letters."
        )
    if not TELUGU_BLOCK.search(text):
        raise TextValidationError("Text must contain Telugu script.")
    allowed = set(VOWELS) | set(SIGNS) | set(CONSONANTS) | set(PUNCTUATION)
    allowed |= {"్", "ం", "ః", "\u200c", "\u200d", "\u200b", " ", "\n", "\t"}
    unknown = {c for c in text if c not in allowed and c not in SKIP}
    if unknown:
        raise TextValidationError(
            "Unsupported characters for this model: " + " ".join(sorted(unknown))
        )
    return text


def _anusvara(next_char: str) -> str:
    """Classic Telugu anusvara place assimilation (used by the official rules)."""
    if next_char in {"క", "ఖ", "గ", "ఘ", "ఙ"}:
        return "ng"
    if next_char in {"చ", "ఛ", "జ", "ఝ", "ఞ"}:
        return "nj"
    if next_char in {
        "ట", "ఠ", "డ", "ఢ", "ణ", "త", "థ", "ద", "ధ", "న",
    }:
        return "n"
    return "m"


def phonemize(text: str, tokenizer_path: str) -> list[int]:
    """Convert validated Telugu text to official Vachik phone ids."""
    validate_text(text)
    phones = phone_table(tokenizer_path)
    clean = "".join(c for c in text if c not in "\u200c\u200d\u200b")
    out: list[int] = []

    def word_boundary() -> None:
        if out and out[-1] != phones["_"]:
            out.append(phones["_"])

    i = 0
    while i < len(clean):
        char = clean[i]
        if char in PUNCTUATION:
            if out and out[-1] == phones["_"]:
                out.pop()
            out.append(PUNCTUATION[char])
            i += 1
            if i < len(clean) and not clean[i].isspace():
                word_boundary()
            continue
        if char.isspace():
            word_boundary()
            i += 1
            continue
        if char in VOWELS:
            out.append(phones[VOWELS[char]])
            i += 1
            continue
        if char in CONSONANTS:
            out.append(phones[CONSONANTS[char]])
            j = i + 1
            virama = False
            if j < len(clean) and clean[j] == "్":
                virama = True
                j += 1
            if j < len(clean) and clean[j] in SIGNS:
                out.append(phones[SIGNS[clean[j]]])
                j += 1
            elif not virama:
                out.append(phones["a"])
            if j < len(clean) and clean[j] == "ం":
                out.append(phones[_anusvara(clean[j + 1] if j + 1 < len(clean) else "")])
                j += 1
            i = j
            continue
        if char == "ం":
            out.append(phones["m"])
            i += 1
            continue
        if char == "ః":
            out.append(phones["h"])
            i += 1
            continue
        raise TextValidationError(f"Unhandled Telugu character: {char}")

    while out and out[-1] == phones["_"]:
        out.pop()
    return [phones["<bos>"], *out, phones["<eos>"]]
