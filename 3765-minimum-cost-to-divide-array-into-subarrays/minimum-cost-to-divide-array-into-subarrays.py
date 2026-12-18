
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix1 = [0] * (n + 1)
        prefix2 = [0] * (n + 1)

        for i in range(n):
            prefix1[i + 1] = prefix1[i] + nums[i]
            prefix2[i + 1] = prefix2[i] + cost[i]

        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = float('inf')

            for j in range(i, n):
                a = prefix1[j + 1] * (prefix2[j + 1] - prefix2[i])
                b = k * (prefix2[n] - prefix2[i])

                dp[i] = min(dp[i], a + b + dp[j + 1])

        return dp[0]
