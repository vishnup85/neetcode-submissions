class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)


        for row_idx in range(0, 9):
            for col_idx in range(0, 9):
                val = board[row_idx][col_idx]
                if '.' in val:
                    continue

                box = (row_idx //3, col_idx//3)

                if val in rows[row_idx] or val in cols[col_idx] or val in boxes[box]:
                    return False
                    
                rows[row_idx].add(val)
                cols[col_idx].add(val)
                boxes[box].add(val)

        return True

                