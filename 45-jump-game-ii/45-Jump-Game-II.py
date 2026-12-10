class Solution:
    def jump(self, nums: list[int]) -> int:
        '''
        n = len(nums)
        dp = [float('inf') for _ in range(n)]
        dp[0] = 0
        
        for i in range(n):
            for j in range(i + 1, n):
                if j - i > nums[i]:
                    break
                
                dp[j] = min(dp[j], dp[i] + 1)
        
        return dp[n - 1]
        '''
        jump = 0
        cur_end = 0
        farthest = nums[0]
        
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            if i == cur_end:
                jump += 1
                cur_end = farthest
        
        return jump