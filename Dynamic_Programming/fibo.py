## FIBONACCI SEQUENCE FOR LARGE VALUE OF NUM
from datetime import datetime

## THIS IS TOO SLOW
### WITHOUT MEMOIZATION IT TOOK MORE THEN 1MIN AND I ABORT IT
## Time complexity O(2**n)
## space complexity O(n) func call stack

def fibo(n):
    if n < 2: return n
    return fibo(n-2) + fibo(n-1)
print(fibo(50)) 

# CREATING WITH MEMOIZATION
start = datetime.now()
def fibo_memo(n,memo={}):
    if n in memo: return memo[n]
    if n < 2: return n
    memo[n] = fibo_memo(n-2,memo)+fibo_memo(n-1,memo)
    return memo[n]
print(fibo_memo(120))
print("Time taken : ",datetime.now()-start)

# TRYING TO DO WITH SIMPLE LOOP
start = datetime.now()
## Time complexity O(n)
## Space complexity O(n) # func call stack + memo dictionary
def fibo_loop(n):
    first = 0
    second = 1
    next = first+second
    if n < 2: return n

    for i in range(n-1):
        first,second = second,next
        next = first+second
    return next
           
print(fibo_loop(200))
print("Time taken : ",datetime.now()-start)

