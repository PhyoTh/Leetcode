class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        result = []

        def backtrack(start: int, candidates: list[int]):
            nonlocal result

            if start <= n:
                result.append(candidates[:])

            for i in range(start, n):
                candidates.append(nums[i])
                backtrack(i + 1, candidates)
                candidates.pop()
        
        backtrack(0, [])
        return result