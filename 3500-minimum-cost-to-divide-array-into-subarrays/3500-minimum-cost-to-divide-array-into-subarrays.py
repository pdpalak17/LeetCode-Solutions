from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        preN = [0] * (n + 1)
        preC = [0] * (n + 1)

        for i in range(n):
            preN[i + 1] = preN[i] + nums[i]
            preC[i + 1] = preC[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                curr = (
                    preN[i] * (preC[i] - preC[j])
                    + k * (preC[n] - preC[j])
                )

                dp[i] = min(dp[i], dp[j] + curr)

        return dp[n]