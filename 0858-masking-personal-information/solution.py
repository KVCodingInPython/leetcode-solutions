class Solution(object):
    def maskPII(self, s):
        """
        :type s: str
        :rtype: str
        """
        isEmail = False
        if "@" in s:
            isEmail = True
        
        res = ""
        if isEmail:
            res += s[0].lower()
            for i in range(5):
                res += "*"
            
            found_index = 0
            for i in range(len(s)):
                if s[i + 1] == "@":
                    found_index = i + 1
                    res += s[i].lower()
                    break

            res += "@"
            for i in range(found_index + 1, len(s)):
                res += s[i].lower()

        else:
            digit_length = 0
            digits = ""
            for i in range(len(s)):
                if s[i].isdigit():
                    digit_length += 1
                    digits += s[i]
            
            country_code_length = digit_length - 10
 
            if country_code_length == 0:
                res += "***-***-"
            
            elif country_code_length == 1:
                res += "+*-***-***-"
            
            elif country_code_length == 2:
                res += "+**-***-***-"

            else:
                res += "+***-***-***-"
            
            res += digits[-4:]
        
        return res
                
            







        
