class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sMap = {}
        for i in range(len(s)):
            if s[i] not in sMap:
                sMap[s[i]] = 1
            else:
                sMap[s[i]] += 1
        for i in range(len(t)):
            if t[i] not in sMap:
                return False
            else:
                sMap[t[i]] += 1
        for i in sMap.values():
            if i % 2 != 0:
                return False
        
        return True
