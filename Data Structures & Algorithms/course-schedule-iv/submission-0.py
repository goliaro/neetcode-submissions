class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        graph = {i:[] for i in range(numCourses)}
        indegree = {i:0 for i in range(numCourses)}
        prereqs = {i: set() for i in range(numCourses)}
        for a,b in prerequisites:
            graph[a].append(b)
            indegree[b] += 1

        # result = []
        queue = deque([])
        for n in indegree:
            if indegree[n] == 0:
                queue.append(n)
        
        while queue:
            n = queue.popleft()
            # result.append(n)
            for neighbor in graph[n]:
                indegree[neighbor] -= 1
                prereqs[neighbor].update(prereqs[n])
                prereqs[neighbor].add(n)
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        answer=[query[0] in prereqs[query[1]] for query in queries]
        return answer