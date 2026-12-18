class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            s_chars = {}
            for char in s:
                if char in s_chars:
                    s_chars[char] += 1
                else:
                    s_chars[char] = 1
            t_chars = {}
            for char in t:
                if char in t_chars:
                    t_chars[char] += 1
                else:
                    t_chars[char] = 1
        
        return s_chars == t_chars