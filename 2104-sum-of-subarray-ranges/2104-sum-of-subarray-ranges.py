class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        stack = []

        # Contribution as maximum
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                j = stack.pop()
                left = stack[-1] if stack else -1
                ans += nums[j] * (j - left) * (i - j)

            stack.append(i)

        stack = []

        # Contribution as minimum
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                j = stack.pop()
                left = stack[-1] if stack else -1
                ans -= nums[j] * (j - left) * (i - j)

            stack.append(i)

        return ans