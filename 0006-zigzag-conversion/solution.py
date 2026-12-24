class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # Max number of columns is 
        if numRows == 1 or numRows >= len(s):
            return s

        # Just 1 string per row instead of a full 2D grid
        rows = [""] * numRows
        curr_row = 0
        ONDIAGONAL = False

        for char in s:
            rows[curr_row] += char

            if curr_row == numRows - 1:
                ONDIAGONAL = True
            elif curr_row == 0:
                ONDIAGONAL = False

            if ONDIAGONAL:
                curr_row -= 1
            else:
                curr_row += 1

        return "".join(rows)
