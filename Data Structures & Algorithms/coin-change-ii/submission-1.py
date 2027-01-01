class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ways = {}

        coins = sorted(coins)
        
        def dfs(i, left):
            if left == 0:
                return 1 #only way is to take no coins
            if i>=len(coins):
                return 0 # no way to pick a coin
            
            if (i,left) in ways:
                return ways[(i,left)]
            
            res=0
            if left-coins[i] >= 0:
                res = dfs(i+1, left) + dfs(i, left-coins[i])
            ways[(i,left)] = res
            return res

        return dfs(0,amount)