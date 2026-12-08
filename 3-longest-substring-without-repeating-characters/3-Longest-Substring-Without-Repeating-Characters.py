class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        length = 0
        seen = set()

        start = 0
        for end in range(n):
            while s[end] in seen:
                seen.remove(s[start])
                start += 1
            
            seen.add(s[end])
            length = max(length, end - start + 1)
        
        return length