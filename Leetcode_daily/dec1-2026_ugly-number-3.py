"""
1201. Ugly Number III
Medium
Topics
premium lock icon
Companies
Hint
An ugly number is a positive integer that is divisible by a, b, or c.

Given four integers n, a, b, and c, return the nth ugly number.

 

Example 1:

Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.
Example 2:

Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.
Example 3:

Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
 

Constraints:

1 <= n, a, b, c <= 109
1 <= a * b * c <= 1018
It is guaranteed that the result will be in range [1, 2 * 109].
"""
# it will take O(2*10^9) in worst case senario
def brute_force(n, a, b, c):
    i = min(a,b,c)
    num = i
    count = 1
    while count != n:
        if i%a == 0 or i%b == 0 or i%c == 0:
            count += 1
            num = i
        i += 1

    return num

""" 
Approach is the find the count of the each value using the formula
count(X) = (x/a + x/b + x/c) - (x/lcm(a,b) + x/ lcm(b,c) + x/lcm(c,a) ) + x/lcm(a,b,c)
then run the binary search be we have to make sure to minimum the number using the
count <= n and update ans = mid when this encounter
"""
def optimize(n, a, b, c):
    left = min(a,b,c)
    right = 2*10**9
    ans = -1
    import math
    lcm_ab = math.lcm(a,b)
    lcm_bc = math.lcm(b,c)
    lcm_ca = math.lcm(c,a)
    lcm_abc = math.lcm(a,b,c)
    while left <= right:
        mid = left + (right-left)//2

        count = mid//a + mid//b + mid//c
        # removing the duplicate values
        # we can use math.lcm() but it can be out of range of integer so we are using the gcd * lcm = a*b formular
        count = count - (mid//lcm_ab + mid//lcm_bc + mid//lcm_ca)
        # now adding the common multiplier of all three
        count += mid//lcm_abc

        if count >= n:
            ans = mid
            right = mid-1
        else:
            left = mid+1
    return ans

n = 4
a = 2
b = 3
c = 4

print(optimize(n,a,b,c))
