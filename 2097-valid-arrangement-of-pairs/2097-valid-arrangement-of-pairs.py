from collections import defaultdict, Counter

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        indegree = Counter()
        outdegree = Counter()

        for u, v in pairs:
            adj[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            u = stack[-1]

            if adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]