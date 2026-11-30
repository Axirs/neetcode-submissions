class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        square = collections.defaultdict(set)
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue
                sqr_key = (i//3,j//3)
                if (val in rows[i] or
                    val in cols[j] or
                    val in square[sqr_key]):
                    return False
                rows[i].add(val)
                cols[j].add(val)
                square[sqr_key].add(val)
        return True

            