from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
            
        s_map = defaultdict(int)
        t_map = defaultdict(int)

        for char in s:
            s_map[char] += 1
        
        for char in t:
            t_map[char] += 1
        
        for k in s_map.keys():
            if t_map.get(k):
                if s_map[k] != t_map[k]:
                    return False
            else:
                return False
        return True