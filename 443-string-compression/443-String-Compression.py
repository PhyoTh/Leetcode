class Solution:
    def compress(self, chars: list[str]) -> int:
        s = ''
        cur = ''
        count = 0
        for char in chars:
            if char != cur:
                s += cur
                s += str(count) if count > 1 else ''
                cur = char
                count = 0
            count += 1
        s += cur
        s += str(count) if count > 1 else ''

        result = len(s)
        for i in range(result):
            chars[i] = s[i]
        return result