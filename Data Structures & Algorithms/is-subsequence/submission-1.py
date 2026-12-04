class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True
        i, n = 0, len(s)
        for j in range(len(t)):
            if t[j] == s[i]:
                i += 1
            if i == n:
                return True
        return False
            