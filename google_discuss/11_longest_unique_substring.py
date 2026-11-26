# Longest Substring Without Repeating Characters


# use set and two pointer Time O(n) and space O(min(n, char_set)) charset for lower alphabet = 26, ASCII = 128 and unicode = n conside karna kyu ki lakho symbol ho sakte hai
# longest substring without repearing charater with 2n operation of inserting and removing
def longest_substing_without_repetition(text):
    char_set = set()
    i = 0
    max_len  = 0
    for j in range(len(text)):
        char = text[j]
        # remove the element until the current char not removed
        while char in char_set:
            char_set.remove(text[i])
            i += 1
        char_set.add(char)
        max_len = max(max_len, j-i+1)

    return max_len


def longest_substing_without_repetition_op(text):
    char_index = {}
    max_len = 0

    i = 0
    for j in range(len(text)):
        char = text[j]
        if char in char_index:
            if i <= char_index[char]:
                i = char_index[char]+1
                
        char_index[char] = j

        max_len = max(max_len, j-i+1)
    return max_len

test_cases = [
    "",          # Edge case: Empty string (Expected: 0)
    "a",         # Edge case: Single character (Expected: 1)
    "bbbbb",     # All duplicates (Expected: 1)
    "abcdef",    # All unique characters (Expected: 6)
    "abcabcbb",  # Standard repeating pattern (Expected: 3)
    "pwwkew",    # Substring vs Subsequence trap (Expected: 3)
    "abba",      # Dictionary 'i' backward-jump trap! (Expected: 2)
    "dvdf",      # Overlap check (Expected: 3 -> "vdf")
    "tmmzuxt"    # Tricky duplicate after jump (Expected: 5 -> "mzuxt")
]

for text in test_cases:
    print(text)
    print(f"uniuque substing length :: ", longest_substing_without_repetition(text))
    print(f"uniuque substing length :: ", longest_substing_without_repetition_op(text))
            


