import sys
from stats import word_count,dictionary,get_book_text, chars_dict_to_sorted_list

def print_report(
    book_path: str,
    num_words: int,
    sorted_chars: list[tuple[str, int]],
) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char, count in sorted_chars:
        if char.isalpha():
            print(f"{char}: {count}")
    print("============= END ===============")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = word_count(book_text)
    char_counts = dictionary(book_text)
    sorted_chars = chars_dict_to_sorted_list(char_counts)
    print_report(book_path, num_words, sorted_chars)


main()