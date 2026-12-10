from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj_list = [[] for _ in range(numCourses)]
        in_deg = [0] * numCourses

        for a, b in prerequisites:
            adj_list[b].append(a)
            in_deg[a] += 1
        
        que = deque([c for c, d in enumerate(in_deg) if d == 0])
        count = 0
        while que:
            node = que.popleft()
            count += 1
            
            for neighbor in adj_list[node]:
                in_deg[neighbor] -= 1
                if in_deg[neighbor] == 0:
                    que.append(neighbor)
        return count == numCourses