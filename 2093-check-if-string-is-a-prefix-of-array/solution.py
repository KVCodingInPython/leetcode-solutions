class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        res_str = ""
        for i in range(len(words)):
            res_str += words[i]
            if res_str == s:
                return True
            
        return False

            


        
