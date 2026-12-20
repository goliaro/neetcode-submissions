class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead_ends = set([d for d in deadends])
        if "0000" in dead_ends or target in dead_ends:
            return -1

        queue=deque([[0,0,0,0,0]])
        visited = {0:True}
        while queue:
            a,b,c,d,steps = queue.popleft()
            s=f"{a}{b}{c}{d}"
            if s == target:
                return steps
            
            for n in [[(a+1)%10,b,c,d], [a,(b+1)%10,c,d], [a,b,(c+1)%10,d], [a,b,c,(d+1)%10],
                      [(a-1)%10,b,c,d], [a,(b-1)%10,c,d], [a,b,(c-1)%10,d], [a,b,c,(d-1)%10]]:
                s_next = f"{n[0]}{n[1]}{n[2]}{n[3]}"
                if s_next not in visited and s_next not in dead_ends:
                    visited[s_next] = True
                    queue.append(n+[steps+1])
        return -1