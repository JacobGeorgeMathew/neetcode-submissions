class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = "".join(sorted(s))
        b = "".join(sorted(t))
        if a.lower() == b.lower():
            return True
        return False