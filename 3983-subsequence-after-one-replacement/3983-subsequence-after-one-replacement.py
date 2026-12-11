class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        if n > len(t):
            return False

        p0 = p1 = 0

        for ch in t:
            if p1 < n and s[p1] == ch:
                p1 += 1

            if p0 < n:
                p1 = max(p1, p0 + 1)

                if s[p0] == ch:
                    p0 += 1

            if p1 == n:
                return True

        return False