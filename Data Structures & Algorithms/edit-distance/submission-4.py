class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # m,n=len(word1),len(word2)
        # dp=[[m*n]*(n+1) for _ in range(m+1)]
        # # word 2 finished: cost: deleting all remaining letters from word1
        # for i in range(m+1):
        #     dp[i][n] = m-i
        # # word1 finished: cost: inserting all missing letters from word2
        # for j in range(n+1):
        #     dp[m][j] = n-j
        
        # for i in range(m-1, -1, -1):
        #     for j in range(n-1, -1, -1):
        #         if word1[i] == word2[j]:
        #             dp[i][j] = dp[i+1][j+1]
        #         else:
        #             dp[i][j] = min(
        #                 # insert
        #                 1 + dp[i][j+1],
        #                 # delete
        #                 1 + dp[i+1][j],
        #                 # replace
        #                 1 + dp[i+1][j+1]
        #             )
        # return dp[0][0]

        m,n = len(word1), len(word2)
        if m>n:
            m,n = n,m
            word1, word2= word2, word1
        
        # last row: done with word1, fill with cost of inserting remaining chars
        old_dp = [n-i for i in range(n+1)]
        dp = [0]*(n+1)

        for i in range(m-1, -1, -1):
            dp[n] = m-i
            for j in range(n-1, -1, -1):
                if word1[i] == word2[j]:
                    dp[j] = old_dp[j+1]
                else:
                    dp[j] = 1+min(
                        # insert
                        dp[j+1],
                        # delete
                        old_dp[j],
                        # replace
                        old_dp[j+1]
                    )
            old_dp = dp[:]
        
        return old_dp[0]