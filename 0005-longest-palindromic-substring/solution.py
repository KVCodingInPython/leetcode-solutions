class Solution:
    def longestPalindrome(self, s: str) -> str:
        # "babad" -> "b" -> Palindrome length = 1, palindrome = "b" -> "ba" -> "bab" -> palindrome length = 3, palindrome = "bab", -> "baba" -> "babad"
        max_palindrome_length = float('-inf')
        memo = {} # Keys '(i, j)', (Starting position of substring, end position of substring), value (max_string)
        for i in range(len(s)):
            memo[(i, i)] = True
        
        max_palindrome = s[0]
        # 0 < j < len(s), i n
        # Then if we know all i=j in memo, check all i < j
        # i = 0: -> (0, 1) using (0, 0) and (0, 1) lengths, -> (0, 2)
        # if i == j: continue
        i = len(s) - 2
        j = i + 1
        while i >= 0 and j < len(s):
            
            t = s[i : j + 1]
            if j - i == 1 and s[i] == s[j]:
                memo[i, j] = True
                if len(t) > len(max_palindrome):
                    max_palindrome = t

            elif s[i] == s[j] and memo[(i + 1, j - 1)] == True:
                memo[(i, j)] = True
                if len(t) > len(max_palindrome):
                    max_palindrome = t
            else:
                memo[(i, j)] = False
                
            
            j += 1
            if j == len(s):
                i -= 1
                j = i + 1


        return max_palindrome
        
        




        
