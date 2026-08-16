"""
Problem Statement: you are at the top-left of the n*m grid you have to reach the bottom-right corner so list how many way we have to reach that destination, you are only allow to move DOWN and RIGHT

Input: n = 3, m = 2
Output: 3, 
Explanation:
    1. right, down, down
    2. down, down, right
    3. down, right, down

Input: n = 2 and m = 1
Output: 1
Explanation: only one move DOWN side

for any value where row or column is 0 means that the move is not possible
"""
from datetime import datetime
# without memoization 
## Time complexity O(2**(n+m))
## Space complexity O(n+m)
def grid_traveler(n,m):
    if (n == 2 and m == 1) or (n == 1 and m == 2): return 1
    if n == 0 or m == 0: return 0
    return grid_traveler(n-1,m)+grid_traveler(n,m-1) # that is the DOWN + RIGHT side
st = datetime.now()
print(grid_traveler(20,10))
print("Time Taken : ",datetime.now()-st)

# grid traveler problem with the memoization
# the observation is n*m grid is same as the m*n meand row and column interchange does not impact on our traverler overall ways to path


## TIME COMPLEXITY O(n+m)
## SPACE COMPLEXITY O(n+m) due to function stack and memo
def grid_traveler_memo(n,m,memo={}):
    if (n,m) in memo: return memo[(n,m)]
    elif (m,n) in memo: return memo[(m,n)]

    if ( n == 2 and m == 1) or (n == 1 and m == 2): return 1
    if n == 0 or m == 0: return 0

    memo[(n,m)] = grid_traveler_memo(n-1,m,memo)+grid_traveler_memo(n,m-1,memo) # DOWN + RIGHT
    return memo[(n,m)]

st = datetime.now()
print(grid_traveler_memo(20,10))
print("Time Taken : ",datetime.now()-st)