class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = defaultdict(set)
        for row in board: 
            count_set = set() 
            for i in range(9):
                if row[i] in count_set:
                    return False
                if row[i] != '.':
                    count_set.add(row[i])


        for i in range(9):
            count_set = set() 
            for row in board: 
                if row[i] in count_set:
                    return False
                if row[i] != '.':
                    count_set.add(row[i])

        for row_idx in range(0, 9):
            for col_idx in range(0, 9):
                box_row = row_idx // 3
                box_col = col_idx // 3
                box = (box_row, box_col)
                val = board[row_idx][col_idx]
                if val in boxes[box] and val!='.':
                    return False
                boxes[box].add(val)


        return True

                