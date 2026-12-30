class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        distinct_str = ""
        string_freq = {}
        n = len(arr)

        for i in range(len(arr)):
            if arr[i] not in string_freq:
                string_freq[arr[i]] = 1
            
            else:
                string_freq[arr[i]] = 0


        for string in arr:
            if string_freq[string] == 1:
                k -= 1
            
            if k == 0:
                return string
            
        
        return distinct_str

                

        
