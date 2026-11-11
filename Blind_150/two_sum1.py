# two sum is the calssic question in which we have to return the index of two element which sum is equal to the given target

def two_sum(nums, t):
    # approach is to use hashmap to store the index -> complement (t- nums[i]) this will tell that if my nums array contain t- current value then this must sum up to t which is the target so

    hashmap = {}
    for i in range(len(nums)):
        if nums[i] in hashmap:
            return hashmap[nums[i]], i
        hashmap[t-nums[i]] = i


nums = [2,7,11,15]
target = 9

print(two_sum(nums, target))