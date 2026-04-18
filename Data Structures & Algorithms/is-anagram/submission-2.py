class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        letA, letB = {}, {}

        for i in range(len(s)):
            letA[s[i]] = 1 + letA.get(s[i], 0)
            letB[t[i]] = 1 + letB.get(t[i], 0)

        if letA != letB:
            return False
        return True