class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m,n=len(word1),len(word2)
        dp=[[m*n]*(n+1) for _ in range(m+1)]
        # word 2 finished: cost: deleting all remaining letters from word1
        for i in range(m+1):
            dp[i][n] = m-i
        # word1 finished: cost: inserting all missing letters from word2
        for j in range(n+1):
            dp[m][j] = n-j
        
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i+1][j+1]
                else:
                    dp[i][j] = min(
                        # insert
                        1 + dp[i][j+1],
                        # delete
                        1 + dp[i+1][j],
                        # replace
                        1 + dp[i+1][j+1]
                    )
        return dp[0][0]
            