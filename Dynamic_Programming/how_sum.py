"""
how_sum :

write a function how_sum that takes target_sum and numbers and try to find that sum of number from the number can be add up to get the target_sum
constraints are :
1. it should return true if possible else false
2. we can use an element as many times as needed
3. you may assumes that all input numbers are non-negative  
return the array of number which sum equals to the target
"""

### TIME COMPLEXITY O(n**m)
### SPACE COMPLEXITY O(m)
def how_sum(target,nums,res=[]):
    if target < 0: return None
    if target == 0: return []

    for num in nums:
        res.append(num)
        ans  = how_sum(target-num,nums,res)
        if ans is not None:
            return res
        # backtracking
        res.pop()
    return None  

### TIME COMPLEXITY O(n*m)
### SPACE COMPLEXITY O(m)
def how_sum(target,nums,res=[],memo={}):
    if target in memo: return memo[target]
    if target < 0: return None
    if target == 0: return []

    for num in nums:
        res.append(num)
        memo[target]  = how_sum(target-num,nums,res)
        if memo[target] is not None:
            return res
        # backtracking
        res.pop()
    return None  


print(how_sum(300,[7,14]))
