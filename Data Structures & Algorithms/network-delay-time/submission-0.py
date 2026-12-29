class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {i+1:[] for i in range(n)}
        for edge in times:
            src, dst, weight = edge
            graph[src].append((dst, weight))
        
        minheap = [(0, k)]
        shortest = {}
        while minheap:
            distance, node = heapq.heappop(minheap)
            if node in shortest:
                continue
            
            shortest[node] = distance

            for (neighbor, weight) in graph[node]:
                dist = distance + weight
                heapq.heappush(minheap, (dist, neighbor))
        if len(shortest) < len(graph):
            return -1
        return max(shortest.values())