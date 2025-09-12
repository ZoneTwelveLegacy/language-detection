import regex
import hanzidentifier
from collections import defaultdict

def detect(text: str) -> dict:
    """
    Classifies characters in a text by their script, with special handling
    for distinguishing between Simplified (zh-Hans) and Traditional (zh-Hant) Chinese.

    Args:
        text: The input string to analyze.

    Returns:
        A dictionary mapping language/script codes to the number of characters found.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    patterns = {
        "en": r"\p{Script=Latin}",
        "ar": r"\p{Script=Arabic}",
        "hi": r"\p{Script=Devanagari}",
        "ko": r"\p{Script=Hangul}",
        "el": r"\p{Script=Greek}",
        "he": r"\p{Script=Hebrew}",
        "th": r"\p{Script=Thai}",
        "ja": r"\p{Script=Hiragana}|\p{Script=Katakana}",
        "num": r"\d",
        "symbol": r"[^\p{L}\d\s]",
        "zh": r"\p{Han}"
    }

    results = defaultdict(int)

    # Isolate all Chinese characters first for special processing
    chinese_text = "".join(regex.findall(patterns["zh"], text))

    if chinese_text:
        hant_count = 0
        hans_count = 0
        common_chars = []

        # First pass: identify unambiguous characters
        for char in chinese_text:
            is_sim = hanzidentifier.is_simplified(char)
            is_trad = hanzidentifier.is_traditional(char)

            if is_sim and not is_trad:
                hans_count += 1
            elif is_trad and not is_sim:
                hant_count += 1
            else:  # Character is common to both scripts
                common_chars.append(char)

        # Second pass: attribute common characters to the dominant script
        if hans_count > hant_count:
            hans_count += len(common_chars)
        else:
            hant_count += len(common_chars)

        if hant_count > 0:
            results["zh-Hant"] = hant_count
        if hans_count > 0:
            results["zh-Hans"] = hans_count

    # Process all other languages and character types
    for lang, pattern in patterns.items():
        if lang != "zh":
            matches = regex.findall(pattern, text)
            if matches:
                results[lang] = len(matches)

    return dict(results)
