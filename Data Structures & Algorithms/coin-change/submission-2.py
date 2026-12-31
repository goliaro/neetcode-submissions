class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # # top down
        # dp={}
        # def dfs(amount_):
        #     if amount_ == 0:
        #         return 0
        #     if amount_ in dp:
        #         return dp[amount_]
        #     res=float("inf")
        #     for coin in coins:
        #         if amount_ - coin >= 0:
        #             res = min(res, 1 + dfs(amount_ - coin))
        #     dp[amount_] = res
        #     return res
        
        # res=dfs(amount)
        # if res == float("inf"):
        #     return -1
        # return res

        # bottom up:
        change=[float("inf")]*(amount+1)
        change[0]=0
        for i in range(amount):
            for coin in coins:
                if i+coin <= amount:
                    change[i+coin] = min(change[i+coin], change[i]+1)
        if change[amount] != float("inf"):
            return change[amount]
        else:
            return -1
