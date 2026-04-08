#  Invert a dictionary
def invert_dict(d):
    invert = {}

    for key, value in dict.items(d):
        invert[value] = key
    return invert

print(invert_dict({'a': 1, 'b': 2, 'c': 3}))