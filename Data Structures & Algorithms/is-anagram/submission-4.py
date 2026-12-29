class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = defaultdict(int)

        if len(s) != len(t):
            return False

        for c in s:
            seen[c] += 1
        
        for c in t:
            seen[c] -= 1
        
        for k in seen:
            if seen[k] != 0:
                return False
        
        return True