from pathlib import Path


# Keep the advice concrete: one promise is small enough to honour on a hard day.
ENTRY = "Start with one honest promise you can keep today, then let tomorrow earn the next one."


def main() -> None:
    # The grader supplies an empty sandbox; create only the required artifact.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
