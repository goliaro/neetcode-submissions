class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp={}
        def dfs(amount_):
            if amount_ == 0:
                return 0
            if amount_ in dp:
                return dp[amount_]
            res=float("inf")
            for coin in coins:
                if amount_ - coin >= 0:
                    res = min(res, 1 + dfs(amount_ - coin))
            dp[amount_] = res
            return res
        
        res=dfs(amount)
        if res == float("inf"):
            return -1
        return res