"""Text analysis of a news article.

Functions:
    count_specific_word(text, word)
    identify_most_common_word(text)
    calculate_average_word_length(text)
    count_paragraphs(text)
    count_sentences(text)
"""

import re
from collections import Counter

ARTICLE_FILE = "News Article for Python Assessment.txt"
DEFAULT_SEARCH_WORD = "apple"

# A "word" is letters/digits, optionally with internal apostrophes.
# Examples: don't, Master's.
WORD_PATTERN = re.compile(r"[A-Za-z0-9]+(?:[''][A-Za-z]+)*")

# A sentence ends with . ! or ? (optionally followed by closing
# quotes/brackets) and then whitespace or the end of the text.
SENTENCE_END_PATTERN = re.compile(r"[.!?]+[\"'”’)\]]*(?=\s|$)")

# Abbreviations whose period should not end a sentence.
ABBREVIATIONS = ("Dr", "Mr", "Mrs", "Ms", "Prof", "Inc", "Ltd", "Co", "St")
ABBREVIATION_PATTERN = re.compile(r"\b(" + "|".join(ABBREVIATIONS) + r")\.")


def extract_words(text):
    """Return a list of lowercase words found in the text."""
    return [word.lower() for word in WORD_PATTERN.findall(text)]


def count_specific_word(text, search_word):
    """Return search_word occurrences (case-insensitive, whole word)."""
    search_word = search_word.strip()
    if not text or not search_word:
        return 0
    pattern = r"\b" + re.escape(search_word) + r"\b"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))


def identify_most_common_word(text):
    """Return the most frequent word, or None if the text has no words."""
    words = extract_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length as a float, ignoring punctuation."""
    words = extract_words(text)
    if not words:
        return 0.0
    total_letters = 0
    for word in words:
        # Count letters/digits only, so apostrophes don't add to the length.
        total_letters += len(re.sub(r"[^A-Za-z0-9]", "", word))
    return total_letters / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs (blocks separated by empty lines)."""
    paragraphs = [
        block
        for block in re.split(r"\n\s*\n", text.strip())
        if block.strip()
    ]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text):
    """Return the number of sentences, minimum 1."""
    cleaned = ABBREVIATION_PATTERN.sub(r"\1", text)
    return len(SENTENCE_END_PATTERN.findall(cleaned)) or 1


def read_article(file_path):
    """Read and return the article text, or None if the file cannot be read."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(
            f"Error: Could not find '{file_path}'. "
            "Put it in the same folder as this script."
        )
    except OSError as error:
        print(f"Error: Could not read '{file_path}': {error}")
    return None


def main():
    article = read_article(ARTICLE_FILE)
    if article is None:
        return

    print("=== News Article Text Analysis ===\n")

    # Default search so the count is always displayed.
    count = count_specific_word(article, DEFAULT_SEARCH_WORD)
    print(f"The word '{DEFAULT_SEARCH_WORD}' appears {count} time(s).")

    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article)}")
    print(f"Number of sentences: {count_sentences(article)}")

    # Let the user search for other words until they quit.
    print("\nSearch for other words (type 'quit' to exit).")
    while True:
        try:
            search_word = input("Enter a word to count: ").strip()
        except EOFError:  # no keyboard input available
            break

        if search_word.lower() == "quit":
            break
        elif not search_word:
            print("Please enter a word.")
        else:
            count = count_specific_word(article, search_word)
            print(f"The word '{search_word}' appears {count} time(s).")


if __name__ == "__main__":
    main()