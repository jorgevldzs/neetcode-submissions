class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()

        for row in board:
            seen.clear()
            for value in row:
                if value == ".":
                    continue
                elif 1 <= int(value) <= 9:
                    if value not in seen:
                        seen.add(value)
                    else:
                        return False
                else:
                    return False

        for i in range(9):
            seen.clear()
            for row in board:
                value = row[i]
                if value == ".":
                    continue
                elif 1 <= int(value) <= 9:
                    if value not in seen:
                        seen.add(value)
                    else:
                        return False

        addition_row = 0
        for _ in range(3):
            addition_column = 0
            for _ in range(3):
                seen.clear()
                for i in range(3):
                    for j in range(3):
                        value = board[i + addition_row][j + addition_column]
                        if value == ".":
                            continue
                        elif 1 <= int(value) <= 9:
                            if value not in seen:
                                seen.add(value)
                            else:
                                return False
                        
                addition_column += 3
            addition_row += 3
            addition_column = 0
                
        return True
