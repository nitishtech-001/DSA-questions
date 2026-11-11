"""
Size of the smallest subset with maximum Bitwise OR

Given an array of positive integers. The task is to find the size of the smallest subset such that the Bitwise OR of that set is Maximum possible. 

Examples: 
Input : arr[] = {5, 1, 3, 4, 2}
Output : 2
Explanation: 7 is the maximum value possible of OR, 5|2 = 7 and 5|3 = 7

Input : arr[] = {2, 6, 2, 8, 4, 5}
Output : 3
Explanation: 15 is the maximum value of OR and set elements are 8, 6, 5 
"""

# 1 Approach One => create all possible combination and find the bitwise or of each one and if you get the maximum value from the previous then update the value

# result = { "no of element", count }
result = {
    "subset_count": 0,
    "subset_element": 0,
    "xor_value": 0
}

def bitwise_or(nums,subset, i):
    if i == len(nums):
        # find the xor of the value present at subset 
        xor = 0
        for val in subset:
            xor = xor | val
        print(subset)
        # when we have higer vlaue of the xor then update
        if xor > result["xor_value"]:
            print(subset,xor)
            result["subset_count"] = 1
            result["subset_element"] = len(subset)
            result["xor_value"] = xor

        # if xor value is greater then previous value then remove previous and insert new details
        elif xor == result["xor_value"] and len(subset) == result["subset_element"]:
            print(subset, xor)
            # increase the count by one
            result["subset_count"] += 1
        elif xor == result["xor_value"] and len(subset) < result["subset_element"]:
            print(subset, xor)
            # then remove the old entries and store new one
            result["subset_count"] = 1
            result["subset_element"] = len(subset)
        return

    # now same as the subset genertion
    # not considering the ith index
    bitwise_or(nums, subset, i+1)

    # includ the ith index
    subset.append(nums[i])

    # move to the next vlaue
    bitwise_or(nums, subset, i+1)

    # backtracking for the 
    subset.pop()


if __name__ == "__main__":
    nums = [5, 1, 3, 4, 2]
    bitwise_or(nums, [],0)
    print(result)




