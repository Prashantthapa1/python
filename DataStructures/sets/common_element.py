# Common elements of two lists
def common_element(a, b):
    common = set(a) & set(b)
    return list(common)

print(common_element([1, 2, 3, 4, 5], [3, 4, 5, 6, 7]))

# list1 = [1, 2, 3, 4 , 23]
# list2 = [3, 4, 6, 2]
# common = set(list1) & set(list2)
# # print(list(common))
# print(common)