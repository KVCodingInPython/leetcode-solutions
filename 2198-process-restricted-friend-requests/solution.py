class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        result = [False] * len(requests)
        self.parents = [i for i in range(n)]
            
        for request in range(len(requests)):
            a, b = requests[request][0], requests[request][1]
            root_a = self.find(a)
            root_b = self.find(b)

            if root_a == root_b:
                result[request] = True

                
            else:
                valid = True
                for x, y in restrictions:
                    root_x = self.find(x)
                    root_y = self.find(y)
                    if root_x == root_a and root_y == root_b or root_x == root_b and root_y == root_a:
                        valid = False
                        break
                    
                if valid == True:
                    result[request] = True
                    self.merge(a, b)
                else:
                    result[request] = False
                
                    
    
        return result
    
    def find(self, x : int) -> int:
        while self.parents[x] != x:
            x = self.parents[x]

        return x
    
    def merge(self, x : int, y : int) -> None:
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x != root_y:
            self.parents[root_x] = root_y
        
        return
    

    




        
