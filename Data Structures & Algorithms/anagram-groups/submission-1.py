class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = {}
        result = []
        for i in strs:
            b = "".join(sorted(i))
            if b in a:
                a[b].append(i)
                continue
            
            a[b] = [i,]

        for k in a.values():
            result.append(k)

        return result
