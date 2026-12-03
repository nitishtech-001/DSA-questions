"""
1202. Smallest String With Swaps
Medium
Topics
premium lock icon
Companies
Hint
You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given pairs any number of times.

Return the lexicographically smallest string that s can be changed to after using the swaps.

 
Example 1:

Input: s = "dcab", pairs = [[0,3],[1,2]]
Output: "bacd"
Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[1] and s[2], s = "bacd"
Example 2:

Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
Output: "abcd"
Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[0] and s[2], s = "acbd"
Swap s[1] and s[2], s = "abcd"
Example 3:

Input: s = "cba", pairs = [[0,1],[1,2]]
Output: "abc"
Explaination: 
Swap s[0] and s[1], s = "bca"
Swap s[1] and s[2], s = "bac"
Swap s[0] and s[1], s = "abc"
 

Constraints:

1 <= s.length <= 10^5
0 <= pairs.length <= 10^5
0 <= pairs[i][0], pairs[i][1] < s.length
s only contains lower case English letters.
"""

# Approch is to create a connected dictionary that give us the information like which index can be swaped
# steps 
# step 1: find the connected index and store the characters in the chars and sort them 
# step 2: now we have the index and there corresponding characters
# do the steps for the rest of the index and there connected indices let's try

def lexiographically_smallest(text, swaps):
    # finding the text having the smallest value after swaps
    word = list(text)
    connected = {}
    for swap in swaps:
        if swap[0] in connected:
            connected[swap[0]].append(swap[1])
        else:
            connected[swap[0]] = [swap[1]]

        if swap[1] in connected:
            connected[swap[1]].append(swap[0])
        else:
            connected[swap[1]] = [swap[0]]

        
    import collections
    # just to check what we get
    visited = [False]*len(text)
    for i in range(len(text)):
        if visited[i]:
                continue
        visited[i] = True
        if i not in connected:
            continue
        # getting the group characters
        # Now check that this text value is present in the connected or not
        
        queue = collections.deque()
        queue.append(i)

        chrs = []
        indexes = []

        while queue:
            curr = queue.popleft()
            indexes.append(curr)
            chrs.append(word[curr])

            # get all neighbours
            neighbours = connected.get(curr, [])

            for neighbour in neighbours:
                if visited[neighbour]:
                    continue
                visited[neighbour] = True
                queue.append(neighbour)

        # after sorting the each group
        chrs.sort()
        indexes.sort()
        # now updating that index and there corresponding value
        for i in range(len(indexes)):
            word[indexes[i]] = chrs[i]

    return "".join(word)



text = "dcab"
pairs = [[0,3],[1,2],[0,2]]

print(lexiographically_smallest(text, pairs))
