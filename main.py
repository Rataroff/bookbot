from stats import get_book_text, text_to_numbers, calc_char, sorted_list
import argparse
import json
import os
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze a book for word and character statistics."
    )
    parser.add_argument(
        "path",
        help="Path to the book txt file (e.g., books/whitefang.txt)",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=None,
        help="Show only the top N characters by frequency",
    )
    parser.add_argument(
        "--alpha-only",
        action="store_true",
        help="Only alphabetic characters",
    )
    parser.add_argument(
        "--words-only",
        action="store_true",
        help="Print only word statistics",
    )
    parser.add_argument(
        "--chars-only",
        action="store_true",
        help="Print only character statistics",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Retrun stats as JSON format",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not os.path.exists(args.path):
        print(f"Error: file not found: {args.path}", file=sys.stderr)
        sys.exit(2)

    show_words = True
    show_chars = True
    if args.words_only and args.chars_only:
        show_words = True
        show_chars = True
    elif args.words_only:
        show_chars = False
    elif args.chars_only:
        show_words = False

    full_text = get_book_text(args.path)
    word_count = text_to_numbers(full_text) if show_words else None
    char_counts = calc_char(full_text) if show_chars else None  # {char: count}

    sorted_items = sorted_list(char_counts) if show_chars else []

    # Filter non-alpha if requested (stats.calc_char lowercases and counts punctuation too)
    if args.alpha_only:
        sorted_items = [item for item in sorted_items if item["char"].isalpha()]

    if args.top is not None and args.top >= 0:
        sorted_items = sorted_items[: args.top]

    if args.json:
        payload = {
            "path": args.path,
            "word_count": word_count if show_words else None,
            "characters": sorted_items if show_chars else None,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    # TExt output
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {args.path}")

    if show_words:
        print("----------- Word Count ----------")
        print(f"Found {word_count} total words")

    if show_chars:
        print("--------- Character Count -------")
        if args.alpha_only:
            print("(Alphabetic characters only)")
        if args.top is not None:
            print(f"(Top {args.top} by frequency)")

        for item in sorted_items:
            print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


if __name__ == "__main__":
    main()
