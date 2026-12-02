from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = defaultdict(list)
        for i, ch in enumerate(s):
            groups[find(i)].append((i, ch))

        ans = list(s)
        for group in groups.values():
            idx = sorted(i for i, ch in group)
            chars = sorted(ch for i, ch in group)
            for i, ch in zip(idx, chars):
                ans[i] = ch

        return ''.join(ans)