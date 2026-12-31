class Solution:
    def rob(self, nums: List[int]) -> int:
        # Top-down solution
        # dp={}
        # def recursion(i):
        #     if i>= len(nums):
        #         return 0
        #     if i in dp:
        #         return dp[i]
        #     res = max(
        #         nums[i] + recursion(i+2),
        #         recursion(i+1)
        #     )
        #     dp[i] = res
        #     return res
        # return recursion(0)

        # Bottom up solution
        # dp[0] = nums[0]
        # dp[1] = nums[1]
        # dp[2] = max(dp[1], dp[0]+nums[2])
        prevprev, prev = 0,0
        for num in nums:
            cur = max(prevprev + num, prev)
            prevprev = prev
            prev = cur
        return prev