# Leetcode #11 ::  Container With Most Water
"""
You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.
Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
Example 2:

Input: height = [1,1]
Output: 1
 

Constraints:

n == height.length
2 <= n <= 10^5
0 <= height[i] <= 10^4
"""
# brute force # faltu
# time O(n^2) and space O(1)
def max_water_contain(heights):
    max_water = 0
    for i in range(len(heights)):
        for j in range(i,len(heights)):
            water_contain = min(heights[i], heights[j])*(j-i)
            max_water = max(water_contain, max_water)

    return max_water

# Optimize solution 
# time O(n) and space O(1)
def max_water_contain_op(heights):
    i = 0
    j = len(heights)-1
    max_water = 0
    while i < j:
        current_water = min(heights[i], heights[j])*(j-i)
        max_water = max(max_water, current_water)

        if heights[i]< heights[j]:
            i += 1
        else:
            j -= 1
    return max_water

test_cases = [  # Standard example (Expected: 49),                       # Minimum length n=2 (Expected: 1),              # Equal heights at ends (Expected: 16),                    # Peak in middle, low ends (Expected: 2),                       # Zero height edge case (Expected: 0),                 # Strictly/mostly increasing (Expected: 4),                 # All equal heights (Expected: 15)
    [1, 8, 100, 2, 100, 4, 8, 3, 7] # Tall peaks close together in middle (Expected: 200)
]

for test in test_cases:
    print("For test ::: ", test)
    print("Max water store is :: ", max_water_contain(test))
    print("Max water store is :: ", max_water_contain_op(test))




