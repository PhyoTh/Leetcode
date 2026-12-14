class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                searchLeft, searchRight = s[l + 1: r + 1], s[l: r]
                return searchLeft == searchLeft[::-1] or searchRight == searchRight[::-1]

            l += 1
            r -= 1
        return True