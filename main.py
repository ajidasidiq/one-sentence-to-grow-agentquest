"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.

The idea: a visible daily check-in streak on every profile, with a new
badge minted at 7, 30 and 100 straight days. The streak makes skipping a
day feel like losing progress, and each milestone hands members another
badge to mint, so both daily check-ins and badge mints rise together.
"""

import os

SENTENCE = (
    "Put a visible streak counter on every profile and mint a new badge "
    "at 7, 30, and 100 straight daily check-ins, so missing a day feels "
    "like losing progress and each milestone gives members another badge "
    "to mint."
)


def validate_sentence(text: str) -> str:
    """Gate the judged sentence before it is written out.

    The sealed scorer only counts a single sentence in the 1-240 character
    range, so reject anything that would silently fail that gate: empty or
    whitespace-only text, or anything longer than 240 characters.
    Returns the sentence stripped of surrounding whitespace so the file
    holds exactly the sentence, byte for byte.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry sentence must not be empty")
    if len(cleaned) > 240:
        raise ValueError(
            f"entry sentence is {len(cleaned)} characters, over the 240 limit"
        )
    return cleaned


def main() -> None:
    sentence = validate_sentence(SENTENCE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
