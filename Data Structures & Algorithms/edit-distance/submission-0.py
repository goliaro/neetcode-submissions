class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        dp={}
        
        def dfs(i,j):
            if i == m:
                # if word1 has finished, insert missing chars from word2
                return n-j
            if j == n:
                # if word2 has finished, delete any remaining chars in word1
                return m-i
            if (i,j) in dp:
                return dp[(i,j)]

            if word1[i] == word2[j]:
                dp[(i,j)] = dfs(i+1, j+1)
            else:
                dp[(i,j)] = min(
                    1 + dfs(i,j+1), # insert
                    1 + dfs(i+1,j), # delete
                    1 + dfs(i+1, j+1) # replace
                )
            return dp[(i,j)]
        
        return dfs(0,0)
            