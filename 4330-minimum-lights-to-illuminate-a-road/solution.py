class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        coverage = 0
        empty = 0

        for i in range(n):
            coverage += diff[i]

            if coverage == 0:
                empty += 1
            else:
                if empty:
                    ans += (empty + 2) // 3
                    empty = 0

        if empty:
            ans += (empty + 2) // 3

        return ans
   
      
        # 4 - 1 = 3
