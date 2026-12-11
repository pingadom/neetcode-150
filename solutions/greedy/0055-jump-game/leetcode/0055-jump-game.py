class Solution:
    def canJump(self, nums: list[int]) -> bool:
        @cache
        def dp(n):
            if n == len(nums)-1:
                return True
            for i in range(nums[n],0,-1):
                if n+i < len(nums) and dp(n+i):
                    return True
            return False
        
        return dp(0)