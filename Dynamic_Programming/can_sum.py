"""
can_Sum :

write a function can_sum that takes target_sum and numbers and try to find that sum of number from the number can be add up to get the target_sum
constraints are :
1. it should return true if possible else false
2. we can use an element as many times as needed
3. you may assumes that all input numbers are non-negative  
"""

### TIME COMPLEXITY O(n**m) Because each node have at most n child and 
#### SPACE COMPLEXITY O(m) due to call stack and m because it is at most higher value but actual space is less than that
def can_sum(target,nums,count):
	if target < 0: return False
	if target == 0 : return True
	for num in nums:
		count[0] += 1
		print(target,num)
		if can_sum(target-num,nums,count):
			return True
	return False

### TIME COMPLEXITY O(m*n)
### SPACE COMPLEXITY O(m)
def can_sum_memo(target,nums,memo={}):
	if target in memo: return memo[target]
	if target == 0: return True
	if target < 0: return False

	for num in nums:
	
		memo[target] = can_sum_memo(target-num,nums,memo)
		if memo[target]:
			return True
		
	return False


target = 3
nums = [2,4,1]
count = [0]
print(can_sum(target,nums,count))
print("Combination : ",count[0])
count[0] = 0
print(can_sum_memo(299,[3,3,6,6,1]))





