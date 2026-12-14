class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        # Count normal pyramids and inverse pyramids
        for rows in (range(m - 1, -1, -1), range(m)):
            prev = [0] * n

            for i in rows:
                curr = grid[i][:]

                for j in range(1, n - 1):
                    if grid[i][j] == 1:
                        curr[j] = 1 + min(
                            prev[j - 1],
                            prev[j],
                            prev[j + 1]
                        )
                        ans += curr[j] - 1

                prev = curr

        return ans