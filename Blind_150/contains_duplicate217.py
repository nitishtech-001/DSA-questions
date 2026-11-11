def contain_duplicate(nums):
    # appraoch is to create a hashset and check if that value already in that mena contain duplicate
    hashset = set()

    for num in nums:
        if num in hashset:
            return True # contain duplicate
        hashset.add(num)
    return False # does not contains duplicate

nums = [2,3,4,5,25,2]
print(contain_duplicate(nums))