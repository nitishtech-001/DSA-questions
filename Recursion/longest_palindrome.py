"""
Given a string S, the task is to find the length of the longest substring which is a palindrome.

Examples: 

Input: S = "aaaabbaa" 
Output: 6 
Explanation: Substring "aabbaa" is the longest palindromic sub-string.

Input: S = "banana" 
Output: 5 
Explanation: Substring "anana" is the longest palindromic sub-string. 
"""
def longest_palindrome_iter(text):
    longest_len = 0
    for i in range(len(text)):
        for j in range(i):
            start = j
            end = i
            ispalindrome = True
            while start <= end:
                if text[start] != text[end]:
                    ispalindrome = False
                    break
                start += 1
                end -=  1
            if ispalindrome:
                longest_len = max(longest_len, i-j+1)

    print("longest palindrome :: ", longest_len)

def op_longest_palindrome_len(text):
    if len(text) < 1:
        print(f"For text {text} , count :: 0")
        return
    longest_len = 1
    # what appraoch we are taking
    # 1. there is center in the palindron we are starting from that value and gradually expanding left and right side
    # 2. in even length palindrome we have two center and in odd length palindrome we have 1 center element

    n = len(text)
    center =0
    max_len = 1
    while center < len(text):
       
        # checking that there is two center element or not 
        left = center-1
        right = center +1
        count = 1
        while center+1 < n and text[center] == text[center+1]:
            right += 1
            count += 1
            center += 1

        while left >= 0 and right < n:
            if text[left] != text[right]:
                break
            count += 2
            left -= 1
            right += 1
        # print(f"For center {i} now center is {center} :: palindrome count :: {count}")
        max_len = max(max_len, count)
        center += 1

    # print(f"For text {text} , count :: {max_len}")
    return max_len


# longest_palindrome_iter("aaaaaaaabbbbbbbbbbbaaaaaaababababababa")
test_case = ["", "a", "ab", "aa", "cbbd", "babad", "aaaaaa", "aaaaa", "racecarxyz", "xyzlevel", "aaaaabbbbaaa", "abacaba", "ababababa", "Aa", "a!b!a"]
for text in test_case:
    op_longest_palindrome_len(text)