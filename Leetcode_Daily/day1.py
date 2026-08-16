"""
3691. Maximum Total Subarray Value II
Hard , Topics : segment tree, heap(priority Queue)

You are given an integer array nums of length n and an integer k.

You must select exactly k distinct subarrays nums[l..r] of nums. Subarrays may overlap, but the exact same subarray (same l and r) cannot be chosen more than once.

The value of a subarray nums[l..r] is defined as: max(nums[l..r]) - min(nums[l..r]).

The total value is the sum of the values of all chosen subarrays.

Return the maximum possible total value you can achieve.

Example 1:
Input: nums = [1,3,2], k = 2
Output: 4

Explanation:
One optimal approach is:

Choose nums[0..1] = [1, 3]. The maximum is 3 and the minimum is 1, giving a value of 3 - 1 = 2.
Choose nums[0..2] = [1, 3, 2]. The maximum is still 3 and the minimum is still 1, so the value is also 3 - 1 = 2.
Adding these gives 2 + 2 = 4.

Example 2:
Input: nums = [4,2,5,1], k = 3
Output: 12

Explanation:
One optimal approach is:

Choose nums[0..3] = [4, 2, 5, 1]. The maximum is 5 and the minimum is 1, giving a value of 5 - 1 = 4.
Choose nums[1..3] = [2, 5, 1]. The maximum is 5 and the minimum is 1, so the value is also 4.
Choose nums[2..3] = [5, 1]. The maximum is 5 and the minimum is 1, so the value is again 4.
Adding these gives 4 + 4 + 4 = 12.

Constraints:
1 <= n == nums.length <= 5*10^4
0 <= nums[i] <= 109
1 <= k <= min(105, n * (n + 1) / 2)
"""


import heapq
import math

class SparseTable:
    """Sparse table for range max or min queries."""
    def __init__(self, arr, func):
        n = len(arr)
        log = [0] * (n + 1)
        for i in range(2, n + 1):
            log[i] = log[i // 2] + 1
        self.log = log
        self.func = func
        # st[j][i] = func over interval [i, i + 2^j - 1]
        self.st = [arr[:]]
        j = 1
        while (1 << j) <= n:
            prev = self.st[-1]
            length = n - (1 << j) + 1
            cur = [0] * length
            half = 1 << (j - 1)
            for i in range(length):
                cur[i] = func(prev[i], prev[i + half])
            self.st.append(cur)
            j += 1

    def query(self, l, r):
        """Query over [l, r] inclusive."""
        length = r - l + 1
        j = self.log[length]
        # use precomputed intervals of length 2^j
        left_val = self.st[j][l]
        right_val = self.st[j][r - (1 << j) + 1]
        return self.func(left_val, right_val)


class Solution:
    def maxTotalValue(self, nums, k):
        n = len(nums)
        # build sparse tables for max and min
        st_max = SparseTable(nums, max)
        st_min = SparseTable(nums, min)

        # max-heap (store negative values)
        heap = []
        # initial candidates: each starting index l, with r = n-1 (largest for that l)
        for l in range(n):
            val = st_max.query(l, n - 1) - st_min.query(l, n - 1)
            heapq.heappush(heap, (-val, l, n - 1))

        ans = 0
        for _ in range(k):
            neg_val, l, r = heapq.heappop(heap)
            val = -neg_val
            ans += val
            # next smaller subarray for the same l is with r-1
            if r > l:
                new_r = r - 1
                new_val = st_max.query(l, new_r) - st_min.query(l, new_r)
                heapq.heappush(heap, (-new_val, l, new_r))

        return ans

# Example usage:
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxTotalSubarrayValue([1,3,2], 2))   # 4
    print(sol.maxTotalSubarrayValue([4,2,5,1], 3)) # 12









