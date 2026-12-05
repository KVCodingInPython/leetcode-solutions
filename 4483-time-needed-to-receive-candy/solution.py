class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        numChildren += 1
            
        while numChildren > 0:
            adult_candies = min(numAdults, 4)
            children_candies = min(numChildren, 8)

            remaining_adult_candies = 4 - adult_candies
            remaining_child_candies = 8 - children_candies

            adults_served = min(numAdults, adult_candies + remaining_child_candies)
            children_served = min(numChildren, children_candies + remaining_adult_candies)

            if children_served == numChildren:
                return time

            numAdults -= adults_served
            numChildren -= children_served

            time += 5


        return time

    
            
            
        
