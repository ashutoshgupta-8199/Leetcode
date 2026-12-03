from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign unique groups to items having group -1
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree):

            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbour in graph[node]:
                    indegree[neighbour] -= 1

                    if indegree[neighbour] == 0:
                        queue.append(neighbour)

            return result

        # Sort groups
        sortedGroups = topoSort(groupGraph, groupIndegree)

        if len(sortedGroups) != m:
            return []

        # Sort items
        sortedItems = topoSort(itemGraph, itemIndegree)

        if len(sortedItems) != n:
            return []

        # Store items group-wise
        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Build final answer
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer
        
        