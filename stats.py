def get_book_text(path_to_file: str) -> str:
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents


def word_count(file_contents: str) -> None:
    words = file_contents.split()
    print(f"Found {len(words)} total words")


def dictionary(file_contents: str) -> dict[str,int]:
    words = file_contents.lower()
    counts: dict[str,int] = {}
    for letter in words:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    return counts


def sort_on(tup:tuple[str,int]) -> int:
    return tup[1]

def chars_dict_to_sorted_list(char_counts:dict[str,int]) -> list[tuple[str, int]]:
    sorted_items: list[tuple[str, int]] = []
    for char, count in char_counts.items():
        sorted_items.append((char, count))
    return sorted(sorted_items,key=sort_on,reverse=True)