class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        rows = len(land)
        columns = len(land[0])
        res = []
        for i in range(rows):
            for j in range(columns):
                if land[i][j] == 1:
                    cur_x, cur_y = i, j
                     # Move down to find the bottom row

                    while cur_x + 1 < rows and land[cur_x + 1][j] == 1:
                        cur_x += 1

                    # Move right to find the rightmost column
                    while cur_y + 1 < columns and land[i][cur_y + 1] == 1:
                        cur_y += 1

                    # Store the rectangle coordinates
                    coords = [i, j, cur_x, cur_y]
                    res.append(coords)

                    # Mark the group as visited
                    for x in range(i, cur_x + 1):
                        for y in range(j, cur_y + 1):
                            land[x][y] = 0

        return res
                        

                    



        
