class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        nrows, ncols = len(grid), len(grid[0])
        n = nrows*ncols
        parents = [i for i in range(n)]
        size = [grid[i//ncols][i%ncols] for i in range(n)]
        max_score = 1

        def find(x):
            while x != parents[x]:
                parents[x] = parents[parents[x]]
                x = parents[x]
            return x
        
        def union(x,y):
            nonlocal max_score
            rx, ry = find(x), find(y)
            if rx == ry:
                return False
            
            if size[rx] < size[ry]:
                parents[rx] = ry
                size[ry] += size[rx]
                max_score = max(max_score, size[ry])
            else:
                parents[ry] = rx
                size[rx] += size[ry]
                max_score = max(max_score, size[rx])
            return True
        
        for i in range(n):
            r,c = i//ncols, i%ncols
            if grid[r][c] == 0:
                continue
            if c+1<ncols and grid[r][c+1]==1:
                union(i, i+1)
            if r+1<nrows and grid[r+1][c] == 1:
                union(i, i+ncols)
        
        # max_score=0
        moves=[[0,-1], [0,1], [-1,0],[1,0]]
        for i in range(n):
            r,c = i//ncols, i%ncols

            if grid[r][c] == 0:
                # score = 1 + size of each distinct root
                score=1
                roots=set({})
                for move in moves:
                    new_r, new_c = r+move[0], c+move[1]
                    if new_r < 0 or new_r >= nrows or new_c < 0 or new_c >= ncols or grid[new_r][new_c] == 0:
                        continue
                    root = find(new_r*ncols+new_c)
                    if root not in roots:
                        roots.add(root)
                        score += size[root]
                max_score = max(max_score, score)
        return max_score



