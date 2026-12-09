from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq_map = Counter(s) # O(n)
        
        for i, char in enumerate(s): # O(n)
            if freq_map[char] == 1:
                return i
        return -1