class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i:[] for i in range(numCourses)}
        indegrees={i:0 for i in range(numCourses)}
        for a,b in prerequisites:
            graph[b].append(a)
            indegrees[a] += 1
        
        queue=deque([])
        for node in indegrees:
            if indegrees[node] ==0:
                queue.append(node)
        result=[]
        while queue:
            node = queue.popleft()
            result.append(node)
            for neighbor in graph[node]:
                indegrees[neighbor] -= 1
                if indegrees[neighbor] == 0:
                    queue.append(neighbor)
        return result if len(result) == numCourses else []