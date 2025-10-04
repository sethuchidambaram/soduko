# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

def solveSudoku(board: list[list[str]]) -> None:
    nor = len(board)
    noc = len(board[0])

    print("the id of board before transitition",id(board))

    board = [[int(cell) if cell != "." else 0 for cell in row] for row in board]
    print("the new board is",board)

    a = [row[:] for row in board]
    print(id(a))
    print("the id of board after transitition",id(board))
    print("the value of a is", a)

    def squarebalanced(board, rowno, columnno, value):
        print("the function square balanced has been called and the value is", value)
        if rowno < 3:
            i = 3
        elif 3 <= rowno < 6:
            i = 6
        else:
            i = 9
        if columnno < 3:
            j = 3
        elif 3 <= columnno < 6:
            j = 6
        else:
            j = 9

        matrix1 = [row[j - 3: j] for row in board[i - 3: i]]
        flatoutput = [item for row in matrix1 for item in row]

        k = 0
        if value in flatoutput:
            print("the value is found in square balanced")
            return False
        else:
            return True

    def rowbalanced(board, rowno, columnno, value):
        print("the rowbalanced function has been called")
        if value in board[rowno]:
            return False
        else:
            #      board[rowno][columnno]=value
            return True

    def columnbalanced(board, rowno, columnno, value):
        print("the column balanced function has been called")
        column1 = [row[columnno] for row in board]
        print("the value of column is", column1)
        if value in column1:
            return False
        else:  # board[rowno][columnno] =value
            return True

    def backtrack(board, a, rowno, columnno):
        i = rowno
        j = columnno - 1
        while i >= 0:
            while j >= 0:
                if a[i][j] == 0:
                    for k in range(board[i][j] + 1, noc + 1):
                        if (
                                rowbalanced(board, i, j, k)
                                and columnbalanced(board, i, j, k)
                                and squarebalanced(board, i, j, k)
                        ):
                            board[i][j] = k
                            return i, j
                    board[i][j] = 0
                j -= 1
            i -= 1
            j = noc - 1
        print(
            "the value of false has been returned and the values of i and j are", i, j
        )
        return False

    i = 0
    j = 0
    while i < nor:
        j = 0
        while j < noc:
            print("the value of i is", i)
            print("the value of j is", j)
            if board[i][j] == 0:
                #      exit()
                k = 0
                found = False
                for k in range(1, noc + 1):
                    if (
                            rowbalanced(board, i, j, k)
                            and columnbalanced(board, i, j, k)
                            and squarebalanced(board, i, j, k)
                    ):
                        print("the value of k is", k)
                        board[i][j] = k
                        print(board)
                        found = True
                        break

                if not found:
                    i, j = backtrack(board, a, i, j)
                    print("the value of i for backtrack", i)
                    print("the value of j is for backtrack", j)
                    print("the function backtracing has been called")
            j += 1
        i += 1
    board = [[str(cell) if cell != 0 else "." for cell in row] for row in board]
    print("the value of board is", board)



sample1= [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
sample2 = [[".",".",".",".",".",".",".",".","."],[".","9",".",".","1",".",".","3","."],[".",".","6",".","2",".","7",".","."],[".",".",".","3",".","4",".",".","."],["2","1",".",".",".",".",".","9","8"],[".",".",".",".",".",".",".",".","."],[".",".","2","5",".","6","4",".","."],[".","8",".",".",".",".",".","1","."],[".",".",".",".",".",".",".",".","."]]
solveSudoku(sample2)