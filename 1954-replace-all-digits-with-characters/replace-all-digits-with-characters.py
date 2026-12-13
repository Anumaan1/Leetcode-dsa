class Solution:
    def replaceDigits(self, s: str) -> str:
        result = ""

        for i in range(len(s)):
            if s[i].isdigit():
                shift = int(s[i])
                ch = chr(ord(s[i-1]) + shift)
                result += ch
            else:
                result += s[i]

        return result