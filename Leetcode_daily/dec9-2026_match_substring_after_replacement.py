"""
LEETCODE ## 2301 Match Substring After Replacement

You are given two strings s and sub. You are also given a 2D character array mappings where mappings[i] = [oldi, newi] indicates that you may perform the following operation any number of times:

Replace a character oldi of sub with newi.
Each character in sub cannot be replaced more than once.

Return true if it is possible to make sub a substring of s by replacing zero or more characters according to mappings. Otherwise, return false.

A substring is a contiguous non-empty sequence of characters within a string.

 
Example 1:
Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
Output: true
Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
Now sub = "l3e7" is a substring of s, so we return true.

Example 2:
Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
Output: false
Explanation: The string "f00l" is not a substring of s and no replacements can be made.
Note that we cannot replace '0' with 'o'.

Example 3:
Input: s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
Output: true
Explanation: Replace the first and second 'e' in sub with '3' and 'd' in sub with 'b'.
Now sub = "l33tb" is a substring of s, so we return true.

Constraints:
1 <= sub.length <= s.length <= 5000
0 <= mappings.length <= 1000
mappings[i].length == 2
oldi != newi
s and sub consist of uppercase and lowercase English letters and digits.
oldi and newi are either uppercase or lowercase English letters or digits.
"""

#   BRUTE FORCE APPROACH   
# for each char in s checking that is available in sub it not then check that can we replace with mapping if not then move to the next char in s
# TIME COMPLEXITY O(n*m*k) , n- len(s), k - len(sub) and k -  len(mappings)
# SPACE COMPLEXITY O(1)
def matchReplacement(s: str, sub: str, mappings: list[list[str]]) -> bool:
    i = 0
    n = len(s)
    
    while i < n:
        
        s_idx = i
        sub_idx = 0

        while s_idx < n and sub_idx < len(sub):
            # check that we rach at the end of
            isMatch = False
            if s[s_idx] == sub[sub_idx]:
                isMatch = True
            # now checking that can we make the first character of sub to the s[i] by mapping the character
            else:
                for old, new in mappings:
                    print("in loop",old, new, sub[sub_idx], s[s_idx])
                    if old == sub[sub_idx] and new == s[s_idx]:
                        isMatch = True
                        break
            
            if isMatch:
                # move to the next character
                print(s_idx, sub_idx, s[s_idx], sub[sub_idx])
                s_idx += 1
                sub_idx += 1
                if sub_idx == len(sub):
                    return True
            else:
                break
        i += 1
    return False


# certain Optimize 
# TIME COMPLEXITY O(k + n*m)
# SPACE COMPLEXITY O(k) # due to set of tuple  of old, new characters

def matchReplacement(s: str, sub: str, mappings: list[list[str]]) -> bool:
    i = 0
    s_n = len(s)
    sub_n  = len(sub)
    # storing the mappings value to set of tuple(old, new ) O(1) lookup fast the execution speed
    char_mapping = set()
    for old, new in mappings:
        char_mapping.add((old, new))

    while i <= s_n - sub_n:
        
        s_idx = i
        sub_idx = 0

        while sub_idx < sub_n:
            # check that we rach at the end of
            if s[s_idx] == sub[sub_idx] or (sub[sub_idx], s[s_idx]) in char_mapping:
                # move to the next character
                s_idx += 1
                sub_idx += 1
                if sub_idx == sub_n:
                    return True
            else:
                break
        i += 1
    return False

s = "fool3e7bar"
sub = "leet"
mappings = [["e","3"],["t","7"],["t","8"]]

print(matchReplacement(s, sub, mappings))


