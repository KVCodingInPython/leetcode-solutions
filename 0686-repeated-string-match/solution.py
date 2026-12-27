class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        max_length = (len(b) - 1) // len(a) + 1
        for i in range(2):
            if b in a * (i + max_length):
                return max_length + i

        return -1
        
                        
                
                
        
        
        
