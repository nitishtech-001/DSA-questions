# question is that we have two input we have to check that both are anagram or not
# Anagram: if two string have same number of character count and then they are angaram irespect of the order of characters

def is_valid_anagram(s,t):
    # approach is to make dictionary that store the character and there respective count in the string and then decrease the count from the second string if after substracting the count of each character is 0 mean valid anagram else not

    # because string only contains alphabet in small letter so we can use array which is fast enough
    # if both have different length than they cann't be the anagrams
    if len(s) != len(t):
        return False
    
    chr_count = [0]*26

    # filling the character count in the list
    for ch in s:
        idx = ord(ch)-ord('a')
        chr_count[idx] += 1

    # now travesing in the string of t and subtrackig the count
    for ch in t:
        idx = ord(ch) - ord('a')
        chr_count[idx] -= 1

    # now checking that any character count is still greater then 0 if yes then this is not anagrams
    for count in chr_count:
        if count > 0:
            return False
    return True


s = "anagram"
t = "nagaramj"

print("is valid anagrams :: ", is_valid_anagram(s,t))
