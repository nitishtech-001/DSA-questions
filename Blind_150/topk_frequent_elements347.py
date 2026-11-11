# we have to find the kth element from the list of numbers
# example 
"""
    given 
        nums = [1,1,1,3,3,2,2,1,2,4,4,5,2]
        k = 3
    Output
        [1, 2, 3] if multiple value have same count then you can retrun any of then 
"""

def topk_element(nums,k):
    # appraoch use the hashmap and buket sort
    # storing the count of each  unique element
    hashmap = {}
    freq = [[] for i in range(len(nums)+1)]

    for num in nums:
        hashmap[num] = hashmap.get(num, 0) + 1

    # now making the frequency array out of this hashmap
    for key, value in hashmap.items():
        # storing it like
        # count -> [list of element that have particular count]
        # for nums = [1,1,1,2,2,3] = [[],[3],[2],[1],[],[],[]]
        freq[value].append(key)

    # now retreving the kthe element from the frequency array
    result = []
    for i in range(len(freq)-1,0, -1):
        for num in freq[i]:
            result.append(num)
            if len(result) == k:
                break
        if len(result) == k:
            break
        # we can also directly return the result when length is k but i prefer this approach
    return result


nums = [1,1,1,2,2,3]
k = 3
print(topk_element(nums,k))