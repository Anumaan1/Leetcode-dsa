
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * n

        for i in range(n):
            v = lights[i]

            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1

                if r + 1 < n:
                    diff[r + 1] -= 1

        ans = 0
        count = 0
        total = 0

        for x in diff:
            total += x

            if total == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3

        return ans
