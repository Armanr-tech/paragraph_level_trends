#!/usr/bin/env python3

import sys

def main():
    for line in sys.stdin:
        sentence = line.strip()

        if not sentence:
            print()
            continue

        words = sentence.split()
        print(len(words))


if __name__ == "__main__":
    main()
