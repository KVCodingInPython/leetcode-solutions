class Solution(object):
    def validMountainArray(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        if len(arr) < 3:
            return False

        CHECK_DECREASING = False
        CHECK_INCREASING = True
        n = len(arr)
        t = max(arr)
        for i in range(n - 1):
            if arr[i] == t:
                CHECK_DECREASING = True
                CHECK_INCREASING = False




            

            if CHECK_INCREASING and arr[i] >= arr[i + 1]:
                return False

            if CHECK_DECREASING and arr[i] <= arr[i + 1]:
                return False


        if arr[n - 1] == t or arr[0] == t:
            return False

        
        return True
                


            
                
                
                
        
