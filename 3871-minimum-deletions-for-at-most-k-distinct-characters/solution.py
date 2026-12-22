class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        char_frequencies = {}
        for i in range(len(s)):
            if s[i] not in char_frequencies:
                char_frequencies[s[i]] = 1
            else:
                char_frequencies[s[i]] += 1
        
        char_frequencies = sorted(char_frequencies.values(), reverse = True)

        return len(s) - sum(char_frequencies[:k])


                

        




            




        
