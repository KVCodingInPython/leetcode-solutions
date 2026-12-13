class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res_str = ""
        for i in range(len(s)):
            if i % 2 == 0:
                res_str += s[i]
            else:
                ascii_val = ord(s[i - 1])
                ascii_val += int(s[i])
                shift_val = chr(ascii_val)
                res_str += shift_val
        
        
        return res_str



