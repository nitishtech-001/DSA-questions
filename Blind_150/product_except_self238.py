# question state that we have given list of numbers we have to find the product except the self
#  we have to return the list of product except self
# example nums = [1,2,4,0] , output = [0,0,0, 8]
def product_except_self(nums):
    zero_count = 0
    zero_idx = -1
    product = 1
    products = [0]*len(nums)

    for i in range(len(nums)):
        num = nums[i]
        if num == 0:
            zero_count += 1
            if zero_count == 2:
                return products
            zero_idx = i
            continue

        product *= num

    if zero_count == 1:
        products[zero_idx] = product
        return products

    for i in range(len(nums)):
        products[i] = product//nums[i]

    return products

# using the nums and don't use any extra space 
def product_except_self_op(nums):
    zero_count = 0
    zero_idx = -1
    product = 1

    for i in range(len(nums)):
        num = nums[i]
        if num == 0:
            zero_count += 1
            if zero_count == 2:
                for i in range(len(nums)):
                    nums[i] = 0
                return nums
            zero_idx = i
            continue

        product *= num

    if zero_count == 1:
        for i in range(len(nums)):
            if i == zero_idx:
                nums[i] = product
            else:
                nums[i] = 0
        return nums

    for i in range(len(nums)):
        nums[i] = product//nums[i]

    return nums


nums = [1,2,3,4,0,0,0]
print(product_except_self(nums))