"""
Given a non-negative integer n, whose binary representation represents a Gray code, convert this Gray code to its equivalent binary number and return the decimal value of that binary number. 

Examples :

Input: n = 4
Output: 7
Explanation: The binary representation of 4 is 100. Treating 100 as a Gray code, its corresponding binary representation is 111, whose decimal value is 7.

Input: n = 7
Output: 5
Explanation: The binary representation of 7 is 111. Treating 111 as a Gray code, its corresponding binary representation is 101, whose decimal value is 5.
"""

# Time complexity : O(log (n)) space : O(logn (n)) -> due to function call stack
class Solution:    
    
    def grayToBinary(self, n):
        binary = self.get_binary(n) # this binary is treated as the gray so now we have to convert it to the binary then it corresponsing value
        
        gray = self.get_gray(binary,0)
        
        # now converting it to the decimal equivalent
        decimal = 0
        degree = 0
        for i in range(len(gray)-1, -1,-1):
            bit = gray[i]
            if bit == "1":
                decimal += 2**degree
            degree += 1
        return decimal
                
        
    # time complexity : log (n) and space log(n) -> function call stack
    def get_binary(self, n):
       
        if n <= 1:
            return str(n)
        
        return self.get_binary(n//2)+ str(n%2)
    
    def get_gray(self, binary,n, result = None):
        
        if result is None:
            result = []
        
        if n == len(binary):
            return "".join(result)
        
        if n >= 1:
            if result[-1] == binary[n]:
                # if the previous bit is same as the now that mean is must be different
                result.append("0")
            else:
                result.append("1")
        else:
            result.append(str(binary[n]))
        
        return self.get_gray(binary, n+1, result)

# iterative approach to solve this problem
def gray_to_binary(n):
    # i am gona use it as the stack
    if n <= 0:
        return 0
    binary = [] # to store the bit of the binary numbers
    temp = n
    while temp > 0:
        if temp&1 == 1:
            binary.append(1)
        else:
            binary.append(0)
       
        temp = temp >> 1
    # now processing from back and save it as the decimal value 
    degree  = len(binary)-1
    prev_bit = -1
    decimal_val = 0
    for i in range(len(binary)-1, -1, -1):
        bit = binary[i]
        if prev_bit == -1:
            prev_bit = bit
            decimal_val += prev_bit*2**degree
        else:
            prev_bit = prev_bit^bit
            decimal_val += prev_bit*2**degree

        degree -= 1


    return decimal_val

def gray_to_binary_1_space(n):
    if n <= 0:
        return 0
    
    ans = n
    while n > 0:
        n >>= 1
        ans ^= n

    return ans


    # I will use a integer variable to store the decimal value 

print(gray_to_binary_1_space(12))

# in the above approach i converting the decimal -> binary this binary is treated as the gray code thenwe convert this gray code to binary again and change it to -> decimal and return it

# n = 10
# ob = Solution()
# print(ob.grayToBinary(n))