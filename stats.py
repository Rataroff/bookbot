def get_book_text(file_path):

    with open(file_path) as f:
        full_text = f.read()

    return full_text


def text_to_numbers(full_text):

    words_splitted = full_text.split()

    count = len(words_splitted)

    return count


def calc_char(full_text):

    text_low = full_text.lower()
    my_list = text_low.split()
    my_dict = {}

    for word in my_list:
        for ch in word:
            if ch in my_dict:
                my_dict[ch] += 1
            else:
                my_dict[ch] = 1

    return my_dict


def sort_on(items):
    return items["num"]


def sorted_list(my_dict):
    new_list = []
    for x, y in my_dict.items():
        temp = {"char": x, "num": y}
        new_list.append(temp)

    new_list.sort(reverse=True, key=sort_on)
    return new_list
