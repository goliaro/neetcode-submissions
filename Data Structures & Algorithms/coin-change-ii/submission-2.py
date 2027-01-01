class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # ## TOP-DOWN
        # ways = {}
        # coins = sorted(coins)
        # def dfs(i, left):
        #     if left == 0:
        #         return 1 #only way is to take no coins
        #     if i>=len(coins):
        #         return 0 # no way to pick a coin
            
        #     if (i,left) in ways:
        #         return ways[(i,left)]
            
        #     res=0
        #     if left-coins[i] >= 0:
        #         res = dfs(i+1, left) + dfs(i, left-coins[i])
        #     ways[(i,left)] = res
        #     return res
        # return dfs(0,amount)

        # Bottom-UP:
        coins = sorted(coins)
        ways=[[0]*(amount+1) for _ in range(len(coins)+1)] # [len(coins), amount]
        # ways[len(coins)][:] = 0 # no way to do anything
        for i in range(len(coins)):
            ways[i][0] = 1 # only one way to get 0 amount: take no coin
        
        for i in range(len(coins)-1, -1, -1):
            for a in range(amount+1):
                if coins[i] > a:
                    continue
                ways[i][a] = ways[i+1][a] + ways[i][a-coins[i]]
        return ways[0][amount]
        
