import regex
import hanzidentifier
from collections import defaultdict

def detect(text: str) -> dict:
    """
    Detects the number of characters by language/script in a text,
    distinguishing between Simplified (zh-Hans) and Traditional (zh-Hant) Chinese,
    and calculates the percentage of each language/script.

    Args:
        text: The input string to analyze.

    Returns:
        A dictionary mapping language/script codes to dictionaries containing:
            - 'num': number of characters
            - 'percent': fraction of total characters
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Define regex patterns for each script/language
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

    # Handle Chinese separately
    chinese_text = "".join(regex.findall(patterns["zh"], text))
    if chinese_text:
        hans_count = 0
        hant_count = 0
        common_chars = []

        for char in chinese_text:
            is_sim = hanzidentifier.is_simplified(char)
            is_trad = hanzidentifier.is_traditional(char)

            if is_sim and not is_trad:
                hans_count += 1
            elif is_trad and not is_sim:
                hant_count += 1
            else:
                common_chars.append(char)

        # Assign common characters to dominant script
        if hans_count >= hant_count:
            hans_count += len(common_chars)
        else:
            hant_count += len(common_chars)

        if hans_count > 0:
            results["zh-Hans"] = hans_count
        if hant_count > 0:
            results["zh-Hant"] = hant_count

    # Process other languages
    for lang, pattern in patterns.items():
        if lang != "zh":
            matches = regex.findall(pattern, text)
            if matches:
                results[lang] += len(matches)

    # Calculate percentages
    total_chars = sum(results.values())
    results_with_percent = {
        lang: {"num": count, "percent": round(count / total_chars, 2)}
        for lang, count in results.items()
    }

    return results_with_percent


if __name__ == "__main__":
    # Example usage
    text = "Hello 你好 世界 123"
    print(detect_with_percentages(text))
