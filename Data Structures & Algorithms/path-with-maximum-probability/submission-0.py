class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        graph = {i:[] for i in range(n)}
        for i, edge in enumerate(edges):
            start,end = edge
            weight = succProb[i]
            graph[start].append((end, weight))
            graph[end].append((start, weight)) # undirected
        
        max_heap=[(-1, start_node)]
        highest_prob={}
        while max_heap:
            prob, node = heapq.heappop(max_heap) # negative dist
            if node in highest_prob:
                continue
            
            if node == end_node:
                return -prob
            
            highest_prob[node] = prob
            
            # add each neighbor (who is not in highest_prob already) to the heap
            for (neighbor, weight) in graph[node]:
                if neighbor in highest_prob:
                    continue
                neighbor_prob = prob * weight # makes it negative
                heapq.heappush(max_heap, (neighbor_prob, neighbor))
        if end_node not in highest_prob:
            return 0
        return -highest_prob[end_node]