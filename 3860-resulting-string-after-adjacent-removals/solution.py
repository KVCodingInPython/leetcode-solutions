class Solution:
    def resultingString(self, s: str) -> str:
        length = len(s)
        t = ""
        i = 0
        while i < len(s) - 1:

            diff = abs(ord(s[i + 1]) - ord(s[i]))

            if diff == 1 or diff == 25:
                s = s[:i] + s[i + 2:]

                if i > 0:
                    i -= 1
            
            else:
                i += 1
          
    

        return s





        
