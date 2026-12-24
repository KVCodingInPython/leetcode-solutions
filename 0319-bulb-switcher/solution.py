class Solution:
    def bulbSwitch(self, n: int) -> int:
        # 3 bulbs -> odd: 1 left on, 3 -> 2 -> 1
        # 0 bulbs -> 0
        # 1 bulb -> 1 
        # 2 bulbs -> 2 on -> 1 on -> 1
        # 4 bulbs -> 4 on -> 2 on -> 1 on -> 2 on
        # 5 bulbs ->
        if n == 0:
            return 0
        
        elif n <= 3:
            return 1
        
        else:
            return isqrt(n)


        # 1, 2, 3, 4, 5
        # 1, 3, 5
        # 1, 5
        # 1, 4, 5
        #1, 4



        # 1, 2, 3, 4, 5, 6, 7, 8, 9
        # 1, 3, 5, 7, 9
        # 1, 5, 6, 7
        # 1, 4, 5, 6, 7, 8
        # 1, 4, 6, 7, 8
        # 1, 4, 7, 8
        # 1, 4, 8
        # 1, 4
        # 1, 4, 9

        
        return -1

        # Find number of square numbers less than or equal to n
