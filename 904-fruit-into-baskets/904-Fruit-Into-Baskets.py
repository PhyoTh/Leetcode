class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        freq_map = {}
        max_window = 0

        start = 0
        for end in range(len(fruits)):
            freq_map[fruits[end]] = freq_map.get(fruits[end], 0) + 1
            while len(freq_map) > 2:
                freq_map[fruits[start]] -= 1
                if freq_map[fruits[start]] == 0:
                    del freq_map[fruits[start]]
                start += 1

            max_window = max(max_window, end - start + 1)

        return max_window