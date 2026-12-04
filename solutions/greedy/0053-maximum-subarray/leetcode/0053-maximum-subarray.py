
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        dp = []
        t = 0
        dp.append(nums[0])
        for n in range(1,len(nums)):
            dp.append(dp[n-1]+nums[n])
        
        print(dp)
        
        def maxDifference(nums):
            min_val = nums[0]
            max_diff = float('-inf')

            for i in range(1, len(nums)):
                max_diff = max(max_diff, nums[i] - min_val)
                min_val = min(min_val, nums[i])

            return max_diff
        
        return max(max(nums),maxDifference(dp),max(dp))
            
        