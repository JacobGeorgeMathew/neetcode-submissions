class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a = [0] * 26

        for i , j in enumerate(s):
            a[ord(j) - ord("a")] += 1
            a[ord(t[i]) - ord("a")] -= 1
        for i in a:
            if i != 0 :
                return False
        return True