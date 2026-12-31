class Solution(object):
    def maxRepeating(self, sequence, word):
        """
        :type sequence: str
        :type word: str
        :rtype: int
        """
        max_k = 0
        original_length = len(word)
        original_word = word
        while len(word) <= len(sequence):
            print(word)
            if word in sequence:
                max_k += 1
            
            word += original_word
            

        return max_k
            
                
                
        
