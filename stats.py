def count_words(book_text):
    return len(book_text.split())


def count_characters(book_text):
    book_characters = {}
    for character in book_text:
        lc = character.lower()
        if lc in book_characters:
            book_characters[lc] += 1
        else:
            book_characters[lc] = 1

    return book_characters


def sort_on(chars):
    return chars["num"]


def sort_dicts_list(character_dicts):
    sorted_dicts = []
    for key in character_dicts:
        sorted_dicts.append({"char": key, "num": character_dicts[key]})

    sorted_dicts.sort(reverse=True, key=sort_on)
    return sorted_dicts
