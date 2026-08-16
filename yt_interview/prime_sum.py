"""
Given N and M, find the minimum number of primes required to make N, you can use the first M primes to do do.

constrainst: 1<= n <= 10^6
             1<= m <= 10^6

# Examples 1
Input : N =10 and M = 1
Output : 5
Explanation : m=1 mean only first prime which is 2
    2*5 = 10 means ans is 5

# Example 2
Input : N = 11 and M = 3
Output: 3
Explanation: m=3 means primes = [2,3,5]
    2*4+3 = 11 , num_count = 5
    2+3*3 = 11 , num_count = 4
    3*2+5 = 11 , num_count = 3 this is the minimum so answer is 3
"""

"""Learning while solving the problems
1. Different way of generating Primes numbes
Ans: 
a. Naive Trail Division T(n (nlogn)^0.5) S(1)
b. sieve of erotosthenes T(NlogNloglogN) S(NlogN)
c. Segmented sieve T(NlogNloglogN) S((nlogn)^0. 5)   cache memory 

"""
def generate_prime(m):
    # assuming m is positive number
    count = 0
    i = 2
    while count < m:
        
        is_prime = True
        for j in range(2,int(i**0.5+1)):
            if i%j == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
            yield i
        i += 1


def min_primes_rec(primes,target,res,temp=[]):
    # we are doing in the recursive way for faster execusion
    if target < 0: return False
    if target == 0:
        # correct answer
        res.extend(temp[:])
        return True
    for prime in primes:
        temp.append(prime)
        if min_primes_rec(primes,target-prime,res,temp):
            return True
        # backtracking means removing element form the temp list
        temp.pop()
    return False


# I am using the basic way to find the prime number
def min_prime(n,m):
    # n -> target value
    # m -> no of prime we can use
    primes = []
    for prime in generate_prime(m):
        primes.append(prime)
    # now we have to use this to find the minimum length substring which some upto m
    primes.sort(reverse=True)
    res = []
    if min_primes_rec(primes,n,res):
        print(res)
    else:
        print("No valid output..")


min_prime(10**3,1)