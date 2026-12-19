class Solution:
    def maxLength(self, arr: List[str]) -> int:

        arr_set = [set(s) for s in arr if len(set(s)) == len(s)]

        max_len=0
        curr = []
        chars_set=set({})
        
        def backtrack(pos):
            nonlocal chars_set, curr, max_len
            if pos >= len(arr_set):
                # max_len = max(max_len, sum([len(s) for s in curr]))
                max_len = max(max_len, len(chars_set))
                return
            
            # add
            if len((arr_set[pos] & chars_set)) == 0:
                chars_set = chars_set | arr_set[pos]
                curr.append(arr_set[pos])
                # explore
                backtrack(pos+1)
                # remove
                chars_set = chars_set - arr_set[pos]
                curr.pop()

            # explore
            backtrack(pos+1)
        
        backtrack(0)
        return max_len
