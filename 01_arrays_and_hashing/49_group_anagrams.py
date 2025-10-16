# Better Solution
# O(m * n) solution for both Time and Space complexity
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Avoid sorting as that's quite expensive
        anagram_map = defaultdict(list) 

        # iterate through each string
        for s in strs:

            # use a tuple to represent frequency count
            freq_cnt = [0] * 26 # represent 26 letters

            for c in s:
                # ord gives us the numeric ASCII representation of the character
                # essentially map a-z to 0-25 index space of our freq_cnt 
                freq_cnt[ord(c) - ord('a')] += 1
            
            # we need to convert list to tuple as lists are not hashable
            anagram_map[tuple(freq_cnt)].append(s)

            # tuples are hashable!
        return list(anagram_map.values())

# Naive Solution
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # I guess group all the anagrams together in the same hashmap

        # Use defaultdict with key as the canonical from of the anagram (characters in sorted order)
        anagram_grps = defaultdict(list)

        # iterate through each string in strs
        for s in strs:
            canonical_form = "".join(sorted(s))
            anagram_grps[canonical_form].append(s)

        return list(anagram_grps.values()) # indexable
