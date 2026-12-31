class Solution:
    def rob(self, nums: List[int]) -> int:
        dp={}
        def recursion(i):
            if i>= len(nums):
                return 0
            if i in dp:
                return dp[i]
            res = max(
                nums[i] + recursion(i+2),
                recursion(i+1)
            )
            dp[i] = res
            return res
        return recursion(0)