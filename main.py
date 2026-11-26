import argparse
from pathlib import Path

from textstats.stats import analyze


def main():
    parser = argparse.ArgumentParser(description="Calculate statistics for a UTF-8 text file.")
    parser.add_argument("file", type=Path, help="path to the text file")
    parser.add_argument("--top", type=int, default=5, help="number of top words (default: 5)")
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top must be a positive integer.")

    try:
        text = args.file.read_text(encoding="utf-8-sig")
        count, top_words, average = analyze(text, args.top)
    except FileNotFoundError:
        parser.error(f"File not found: {args.file}")
    except UnicodeDecodeError:
        parser.error(f"File must be UTF-8 text: {args.file}")
    except OSError as error:
        parser.error(f"Cannot read file {args.file}: {error.strerror}")
    except ValueError as error:
        parser.error(str(error))

    print(f"Word count: {count}")
    print(f"Average word length: {average:.2f}")
    print("Top words:")
    for word, frequency in top_words:
        print(f"  {word}: {frequency}")


if __name__ == "__main__":
    main()
