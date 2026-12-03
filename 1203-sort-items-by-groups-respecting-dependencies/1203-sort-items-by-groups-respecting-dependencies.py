from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        items = [[] for _ in range(m)]
        ig = [[] for _ in range(n)]
        gg = [[] for _ in range(m)]
        idg = [0] * n
        gdg = [0] * m

        for i in range(n):
            items[group[i]].append(i)
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    ig[j].append(i)
                    idg[i] += 1
                else:
                    gg[group[j]].append(group[i])
                    gdg[group[i]] += 1

        def topo(graph, deg, nodes):
            q = deque(x for x in nodes if deg[x] == 0)
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in graph[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == len(nodes) else []

        go = topo(gg, gdg, range(m))
        if not go:
            return []

        ans = []
        for g in go:
            if not items[g]:
                continue
            order = topo(ig, idg, items[g])
            if not order:
                return []
            ans.extend(order)

        return ans