class Solution:
    def decryptMessage(self, s: str) -> str:
        res = ""
        space_count = 0
        for i in range(len(s)):
            if s[i] == " ":
                space_count += 1
                

        shifts = [0] * (space_count + 1)
        shift_counter = 0

        for i in range(len(s)):
            if s[i] == " ":
                shift_counter += 1
                
            if s[i] == '#':
                
                key = 0
                i += 1
                while i < len(s) and s[i].isdigit():
                    key = key * 10 + int(s[i])
                    i += 1

                shifts[shift_counter] = key % 26

          

        shift_counter = 0
        i = 0
        while i < len(s):
            
            if s[i] == " ":
                res += " "
                shift_counter += 1
                i += 1

            elif s[i] == '#':
                i += 1
                while i < len(s) and s[i].isdigit():
                    i += 1

            else:
                
                char_ord = (ord(s[i]) - ord('a'))
                new_ord = (char_ord - shifts[shift_counter]) % 26
                
                new_char = chr(new_ord + ord('a'))
                res += new_char
                i += 1


        return res
                
                

