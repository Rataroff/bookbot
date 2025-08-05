text = "Amsterdam is a beautiful city"
text_low = text.lower()

my_list = text_low.split()
print(f"split {my_list}")
my_dict = {}

count = 0
for word in my_list:
    for ch in word:
        if ch in my_dict:
            my_dict[ch] += 1
        else:
            my_dict[ch] = 1

print(my_dict)

# print(list)

print("----------")

new_list = []
for x, y in my_dict.items():
    temp = {"char": x, "num": y}
    new_list.append(temp)


def sort_on(items):
    return items["num"]


new_list.sort(reverse=True, key=sort_on)
print(new_list)

"""
def sorted_list(my_dict):
    new_list = []
    for  x,y in my_dict.items():
        dict[x] = y
        new_list.append(dict[x])
    
    return new_list
"""

print("-----------")
