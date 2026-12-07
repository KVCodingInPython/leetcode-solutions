class Solution(object):
    def licenseKeyFormatting(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        res = ""
        cleaned = ""

        for char in s:
            if char != "-":
                cleaned += char.upper()
        
        first_group = len(cleaned) % k

        if first_group == 0 and len(cleaned) > 0:
            first_group = k
        
        right = 0
        while right < first_group:
            res += cleaned[right]
            right += 1

        if len(cleaned) - first_group != 0:
            group_count = 0
            res += "-"
            right = first_group
            while right < len(cleaned):
                if group_count == k:
                    res += "-"
                    group_count = 0
                else:
                    res += cleaned[right]
                    group_count += 1
                    right += 1

        return res
            


