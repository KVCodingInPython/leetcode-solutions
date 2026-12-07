class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Find the longest adjacent path of between two hamsters
        dot_count = 0
        for i in range(len(hamsters)):
            if hamsters[i] == ".":
                dot_count += 1
        
        if dot_count == len(hamsters):
            return 0

        right = 0
        total_food_buckets = 0
        while right < len(hamsters):
            if hamsters[right] == "H":
                if right + 1 < len(hamsters) and hamsters[right + 1] == ".":
                    total_food_buckets += 1
                    right += 2
                
                elif right - 1 >= 0 and hamsters[right - 1] == ".":
                    total_food_buckets += 1
                
                else:
                    return -1
            
            right += 1

        return total_food_buckets
                
        
