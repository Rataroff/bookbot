from stats import get_book_text, text_to_numbers, calc_char, sorted_list
import sys

def main():
    args = sys.argv

    if len(args) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path = args[1]
    print("============ BOOKBOT ============")
    full_text = get_book_text(path)
    print(f"Analyzing book found at {path}")
    print("----------- Word Count ----------")
    print(f"Found {text_to_numbers(full_text)} total words")
    dict_of_chars = calc_char(full_text)
    sorted_items = sorted_list(dict_of_chars)
    print("--------- Character Count -------")
    temp = {}
    alpha_sorted = {}
    for dict in sorted_items:
        x, y = dict.values()
        temp[x] = y
        alpha_sorted = {x: temp[x] for x in sorted(temp.keys()) if x.isalpha()}

    for key, value in alpha_sorted.items():
        print(f"{key}: {value}")

    print("============= END ===============")


if __name__ == "__main__":
    main()
