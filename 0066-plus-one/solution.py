class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        n = len(digits)
        string_num = ""
        for i in range(n):
            string_num += str(digits[i])

        num = int(string_num)
        num += 1

        res_num = str(num)

        res = []
        for i in range(len(res_num)):
            res.append(int(res_num[i]))

        return res
        
