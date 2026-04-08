
# First repeated character
def first_repeated(word):
    new_set = set()

    for char in word:
        if char in new_set:
            return char
        elif char not in new_set:
            new_set.add(char)
        else:
            return "none"

print(first_repeated('abcabd'))
print(first_repeated("abcdef"))