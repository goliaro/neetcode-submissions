class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # return all nCk combinations
        results=[]
        current=[]

        def backtrack(i):
            if len(current) == k:
                results.append(current[:])
                return
            
            if len(current) + (n-i+1) < k:
                # not enough numbers left
                return

            # take current number
            current.append(i)
            # backtrack
            backtrack(i+1)
            # remove current number
            current.pop()
            # backtrack
            backtrack(i+1)
        
        backtrack(1)
        return results