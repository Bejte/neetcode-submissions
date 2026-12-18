class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_f = {}
        for i in s:
            if i in s_f:
                s_f[i] += 1
            else:
                s_f[i] = 1
        
        for i in t:
            
            if i in s_f:
                s_f[i] -= 1
                if s_f[i] == 0:
                    s_f.pop(i)
            else:
                return False
        
        return True
        
        