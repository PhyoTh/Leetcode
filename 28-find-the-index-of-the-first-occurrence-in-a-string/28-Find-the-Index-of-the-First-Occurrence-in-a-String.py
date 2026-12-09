class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        window = len(needle)

        for i in range(n): # O(n)
            if haystack[i] == needle[0]:
                if i + window <= n and haystack[i: i + window] == needle: # O(m)
                    return i

        return -1