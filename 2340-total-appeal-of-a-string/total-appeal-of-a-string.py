
class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        total = 0

        for i in range(len(s)):
            ch = s[i]

            total += i - last.get(ch, -1)
            ans += total

            last[ch] = i

        return ans
