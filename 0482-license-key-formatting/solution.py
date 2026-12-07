class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        total_chars = sum(1 for c in s if c != '-')
        size_of_first_group = total_chars % k
        if size_of_first_group == 0:
            size_of_first_group = k

        ans = []
        count = 0
        i = 0
        n = len(s)

        while i < n:
            if count == size_of_first_group:
                count = 0
                break
            if s[i] != '-':
                count += 1
                ans.append(s[i].upper())
            i += 1

        # This case will only appear if the value of k is greater than or equal to the total
        # number of alphanumeric characters in string s
        if i >= n:
            return "".join(ans)

        ans.append('-')
        while i < n:
            if s[i] != '-':
                # Whenever the count is equal to k, we put a '-' after each group
                if count == k:
                    ans.append('-')
                    count = 0
                ans.append(s[i].upper())
                count += 1
            i += 1

        return "".join(ans)

