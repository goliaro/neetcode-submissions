class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] != 0 or grid[n-1][n-1] != 0:
            return -1
        
        # bfs, only 0 cells are usable, start from [0,0], can go each way (not just up down, left, right)
        moves = [[-1,-1], [-1,0], [-1,1],
                [0,-1], [0,1],
                [1,-1], [1,0], [1,1]]

        visited=[[False]*n for _ in range(n)]

        q=deque([(0,0,1)])
        visited[0][0] = True
        while q:
            x,y,d = q.popleft()
            if x==n-1 and y==n-1:
                return d
            for move in moves:
                next_x, next_y = x+move[0], y+move[1]
                if next_x < 0 or next_x >= n or next_y < 0 or next_y >=n or visited[next_x][next_y] or grid[next_x][next_y] != 0:
                    continue
                visited[next_x][next_y] = True
                q.append((next_x, next_y, d+1))
        return -1