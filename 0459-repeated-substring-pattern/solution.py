class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        length = 0
        n = len(s)
        longest_prefix_suffix = [0] * n

        i = 1
        while i < n:
            if s[i] == s[length]:
                length += 1
                longest_prefix_suffix[i] = length
                i += 1
            
            elif length != 0:
                length = longest_prefix_suffix[length - 1]
            
            else:
                longest_prefix_suffix[i] = 0
                i += 1
            
        
        
        candidate_length = n - longest_prefix_suffix[n - 1]

        if n % candidate_length == 0 and longest_prefix_suffix[n - 1] > 0:
            return True
        
        return False
        '''if len(s) == 1:
            return False
        a = [" "] * ((len(s) // 2) + 1)
        a[0] = s[0]
        for i in range(1, (len(s) // 2)):
            a[i] = a[i - 1] + s[i]


        for j in range(len(a)):
            substr_length = len(a[j])
            substr_ = a[j]
            number_of_fits = len(s) // substr_length
            k = len(a[j])
            while k < len(s):
        
                if a[j] != s[k : k + substr_length]:
                    break
               
                
                k += substr_length
      
            if k == len(s):
                return True

        return False
        ''' 


        # 'abc' -> number of fits = 4

            
        '''
            counter = 0
            j = i + 1
            while j < len(s):
                if counter == len(poss_substring):
                    counter = 0
                
                if s[j] != poss_substring[counter]:
                    break
    
                counter += 1
                j += 1
                if j == len(s) and counter == len(poss_substring):
                    return True

        return False
        '''
            

                
        
