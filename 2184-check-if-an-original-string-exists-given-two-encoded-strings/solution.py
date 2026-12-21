class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        memo = {}
        return self.dfs(0, 0, 0, s1, s2, memo)

        
    def dfs(self, first_pos: int, second_pos: int, space_count: int, s1: str, s2: str, memo: dict) -> bool:
        state = (first_pos, second_pos, space_count)
        if state in memo:
            return memo[state]
        
        if first_pos == len(s1) and second_pos == len(s2):
            return space_count == 0
        
        # Check s1's digits
        if first_pos < len(s1) and s1[first_pos].isdigit():
            num = 0
            for k in range(first_pos, len(s1)):
                if not s1[k].isdigit():
                    break
                    
                num = (num * 10) + int(s1[k])
                if self.dfs(k + 1, second_pos, space_count + num, s1, s2, memo):
                    memo[state] = True
                    return True
            
            memo[state] = False
            return False
        
        if second_pos < len(s2) and s2[second_pos].isdigit():
            num = 0
            for k in range(second_pos, len(s2)):
                if not s2[k].isdigit():
                    break
                
                num = (num * 10) + int(s2[k])
                if self.dfs(first_pos, k + 1, space_count - num, s1, s2, memo):
                    memo[state] = True
                    return True
            
            memo[state] = False
            return False
        
        if space_count > 0:
            if second_pos < len(s2) and self.dfs(first_pos, second_pos + 1, space_count - 1, s1, s2, memo):
                memo[state] = True
                return True
        
        elif space_count < 0:
            if first_pos < len(s1) and self.dfs(first_pos + 1, second_pos, space_count + 1, s1, s2, memo):
                memo[state] = True
                return True
        
        else:
            if first_pos < len(s1) and second_pos < len(s2) and s1[first_pos] == s2[second_pos] and self.dfs(first_pos + 1, second_pos + 1, 0, s1, s2, memo):
                memo[state] = True
                return True

        memo[state] = False
        return False


            

            



        
