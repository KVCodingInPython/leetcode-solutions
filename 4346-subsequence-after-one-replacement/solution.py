class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) > len(t):
            return False
        
        a = -1
        b = -1
    
        for ch in s:
            nb = t.find(ch, b + 1)
            b = min(a + 1, len(t) if nb == -1 else nb)
            na = t.find(ch, a + 1)
            a = len(t) if na == -1 else na
            if b >= len(t):
                return False
        
        return True
        
