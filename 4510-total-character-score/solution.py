class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        total_score = 0
        for i in range(len(limits)):
            num_occurrences = limits[i]
            character = chars[i]
            occurrences = 0
            for j in range(len(word)):
                if occurrences == num_occurrences:
                    break
                if word[j] == character:
                    occurrences += 1
            
            total_score += occurrences
        
        return total_score


            

            
        
