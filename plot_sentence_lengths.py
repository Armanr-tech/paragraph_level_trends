#!/usr/bin/env python3.14

import sys
import argparse
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser(
        description="Plot numerical values across paragraph positions."
    )

    parser.add_argument(
        "--relative",
        action="store_true",
        help="Normalize positions to [0, 1] separately for each paragraph."
    )

    args = parser.parse_args()

    data = []
    position = 0
    paragraph = 0

    for line in sys.stdin:
        line = line.strip()

        if not line:
            position = 0
            paragraph += 1
            continue

        data.append({
            "paragraph": paragraph,
            "position": position,
            "value": float(line)
        })

        position += 1

    df = pd.DataFrame(data)

    if df.empty:
        print("No numerical data received.", file=sys.stderr)
        sys.exit(1)

    if args.relative:
        df["position"] = df.groupby("paragraph")["position"].transform(
            lambda x: x / (len(x) - 1) if len(x) > 1 else 0
        )

    sns.set_theme(style="whitegrid")

    sns.lineplot(
        data=df,
        x="position",
        y="value",
        marker="o"
    )

    if args.relative:
        plt.xlim(0, 1)
        plt.xlabel("Relative position in paragraph")
    else:
        plt.xlabel("Position in paragraph")

    plt.ylabel("Value")
    plt.title("Values across paragraph positions")

    plt.tight_layout()
    plt.savefig("sentence_lengths.png", dpi=300)

    print("Plot saved to sentence_lengths.png")

    plt.close()


if __name__ == "__main__":
    main()
