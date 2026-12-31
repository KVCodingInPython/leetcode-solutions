class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        if x >= 70:
            x = x + (t // slowRate)
        
            
        
        else:
            while x < 70:
                t -= fastRate
                if t < 0:
                    break
                x += 1

            if t > 0:
                x = x + (t // slowRate)
        
        if x > 100:
            return 100
            
        return x

        
