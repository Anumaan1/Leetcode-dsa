
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache

        @lru_cache(None)
        def dfs(i, j, diff):

            if i == len(s1) and j == len(s2):
                return diff == 0

            if i < len(s1) and s1[i].isdigit():
                num = 0
                k = i
                while k < len(s1) and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True

            if j < len(s2) and s2[j].isdigit():
                num = 0
                k = j
                while k < len(s2) and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True

            if diff < 0 and i < len(s1) and not s1[i].isdigit():
                if dfs(i + 1, j, diff + 1):
                    return True

            if diff > 0 and j < len(s2) and not s2[j].isdigit():
                if dfs(i, j + 1, diff - 1):
                    return True

            if diff == 0 and i < len(s1) and j < len(s2):
                if not s1[i].isdigit() and not s2[j].isdigit():
                    if s1[i] == s2[j]:
                        return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
