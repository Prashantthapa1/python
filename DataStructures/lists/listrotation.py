#  Rotate a list by k steps
def rotateList(nums, k):
    n = len(nums)
    if n == 0:
        return
    
    k = k % n

    temp = []
    for idx in range(0, n-k):
        temp.append(nums[idx])

    j = 0
    for idx in range(n-k, n):
        nums[j] = nums[idx]
        j += 1

    j = 0
    for idx in range(k, n):
        nums[idx] = temp[j]
        j += 1

nums = [1, 2, 3, 4, 5]
rotateList(nums, 2)
print(nums)