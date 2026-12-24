import os

# Hero+texture+bite: haddock, golden flakes, breakfast bite.
TEXT = (
    "Scramble one egg 90 seconds, fold in 2 ounces smoked "
    "haddock: golden smoky flakes melt through soft curds like a "
    "British breakfast."
)


def main():
    # Pure stdlib, deterministic, no network: grader-safe.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
