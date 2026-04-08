# Remove duplicates preserving order
def remove_duplicates(nums):
    new_list = []
    for num in nums:
        if num not in new_list:
            new_list.append(num)

    return new_list

result = remove_duplicates([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
print(result)