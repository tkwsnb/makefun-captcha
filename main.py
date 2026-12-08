from pathlib import Path

PROMPT_SETUP = "Prove you are human: click every square with a traffic light"
PUNCHLINE = "then explain to me why you hesitated on the bicycle."
TEXT = ", ".join((PROMPT_SETUP, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
