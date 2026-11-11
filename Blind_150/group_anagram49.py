# we have to group same aganagram string in to one list and return that list of lists

# n -> length of the array
# m -> length of the string
# Time complexity : O(n*(m+ n*m )) = n^2*m


def group_anagrams(texts):
    result = []
    for i in range(len(texts)):
        text = texts[i]
        if text == False:
            continue
        # now making the char count for first string and also check that is is taken
        chr_counts = [0]*26

        for ch in text:
            idx = ord(ch)-ord('a')
            chr_counts[idx] += 1

        # now checking for the rest of then is they are valid anagrams or not
        same_anagram = [text]
        for j in range(i+1, len(texts)):
            
            # duplicating the chr_counts
            if texts[j] == False or len(texts[j]) != len(text):
                continue
            duplicate_char_counts = chr_counts.copy()
            if isanagram(duplicate_char_counts, texts[j]):
                same_anagram.append(texts[j])
                texts[j] = False

        result.append(same_anagram)

    return result

def isanagram(chr_counts, s):
    for ch in s:
        idx = ord(ch)-ord('a')
        chr_counts[idx] -= 1
    # now checking all value became 0 or not
    for count in chr_counts:
        if count != 0: 
            return False
    return True

def little_optimize(texts):
    hashmap = {}
    for i in range(len(texts)):
        text = "".join(sorted(texts[i]))
        if text in hashmap:
            # this has the same anagrams
            hashmap[text].append(texts[i])
        else:
            hashmap[text] = [texts[i]]

    # merging all array of same group to an result
    result = []
    for group in hashmap.values():
        result.append(group)

    return result

def optimize(texts):
    # approach is to take make the chr_count as the key of the hashamp and value is the corresponding text
    hashmap = {}
    for text in texts:
        # making the char_counts
        chr_count = [0]*26
        for ch in text:
            idx = ord(ch)-ord('a')
            chr_count[idx] += 1
        # now converting this list in to tuple
        # tup = tuple(chr_count)
        # we can also use the string of number like 0010101011010101 this show the aphabet position and there count this will also work fine
        tup = str(chr_count)
        if tup in hashmap:
            # append to the existing list
            hashmap[tup].append(text)
        else:
            hashmap[tup] = [text]

    # now merge all value of similar anagran to one list
    result = [text_group for text_group in hashmap.values()]

    return result
texts = ["eat","tea","tan","ate","nat","bat"]
print(optimize(texts))