class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        result = []
        for start, end in intervals:
            if result:
                if result[-1][1] > end:
                    continue
                elif start <= result[-1][1] <= end:
                    result[-1] = [result[-1][0], end]
                    continue

            result.append([start, end])

        return result