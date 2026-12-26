class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.rank = [0]*n
    
    def find(self, x):
        while self.parents[x] != x:
            self.parents[x] = self.parents[self.parents[x]]
            x = self.parents[x]
        return x
    
    def union(self, x,y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            # already in the same set
            return False
        
        if self.rank[rx] < self.rank[ry]:
            self.parents[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parents[ry] = rx
        else:
            self.parents[rx] = ry
            self.rank[rx] += 1
        return True
        

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))
        for x,y in edges:
            if not uf.union(x-1,y-1):
                return [x,y]