#!/usr/bin/env python3

import sys
import re
import argparse

ABBREVIATIONS = [
    "Mr", "Mrs", "Ms", "Dr", "Prof", "Rev", "Gen",
    "St", "Sr", "Jr", "vs", "etc", "e.g", "i.e",
    "No", "Fig", "Inc", "Ltd", "Co"
]


def split_sentences(paragraph):
    """Split a paragraph into sentences."""

    for abbr in ABBREVIATIONS:
        paragraph = re.sub(
            rf"\b{re.escape(abbr)}\.",
            abbr + "\uE000",
            paragraph,
            flags=re.IGNORECASE
        )

    paragraph = re.sub(
        r"\b([A-Za-z])\.(?=\s*[A-Za-z]\.)",
        lambda m: m.group(1) + "\uE000",
        paragraph
    )

    sentences = re.split(
        r'(?<=[.!?])["\'”’)\]]*\s+(?=["\'“‘(\[]*[A-Z])',
        paragraph
    )

    sentences = [
        s.replace("\uE000", ".").strip()
        for s in sentences
    ]

    return [s for s in sentences if s]


def tokenize(text, preserve_paragraphs=True):
    """Tokenize text while optionally preserving paragraph boundaries."""

    text = text.replace("\r\n", "\n").replace("\r", "\n")

    paragraphs = re.split(r"\n\s*\n+", text.strip())

    output = []

    for paragraph in paragraphs:
        paragraph = re.sub(r"\s+", " ", paragraph).strip()

        if not paragraph:
            continue

        sentences = split_sentences(paragraph)
        output.extend(sentences)

        if preserve_paragraphs:
            output.append("")

    if output and output[-1] == "":
        output.pop()

    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(
        description="Split stdin text into sentences, preserving paragraphs."
)

    parser.add_argument(
        "--no-para",
        action="store_true",
        help="Do not insert empty lines between paragraphs."
    )

    args = parser.parse_args()

    text = sys.stdin.read()

    result = tokenize(
        text,
        preserve_paragraphs=not args.no_para
    )

    print(result)


if __name__ == "__main__":
    main()
