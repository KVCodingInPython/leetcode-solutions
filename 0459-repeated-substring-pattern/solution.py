class Solution(object):
    def repeatedSubstringPattern(self, s):
        """
        :type s: str
        :rtype: bool
        """
        length = 0
        n = len(s)
        lps = [0] * n
        i = 1
        while i < n:
            if s[i] == s[length]:
                length += 1
                lps[i] = length
                i += 1
            
            elif length != 0:
                length = lps[length - 1]
            
            else:
                lps[i] = 0
                i += 1
            
        candidate_length = n - lps[n - 1]

        if n % candidate_length == 0 and lps[n - 1] > 0:
            return True
        
        return False

        
