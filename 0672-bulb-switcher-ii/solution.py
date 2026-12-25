class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = min(n, 3)


        if presses == 0:
            return 1
        if presses == 1:
            return [2, 3, 4][m - 1]
        
        if presses == 2:
            return [2, 4, 7][m - 1]
        

        return [2, 4, 8][m - 1]
        

        
