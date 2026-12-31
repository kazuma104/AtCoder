from functools import lru_cache

b = [list(map(int, input().split())) for _ in range(2)]
c = [list(map(int, input().split())) for _ in range(3)]


def score(board):
    # 全部埋まった盤面での、直大の点
    total = 0
    for i in range(2):
        for j in range(3):
            if board[i * 3 + j] == board[(i + 1) * 3 + j]:
                total += b[i][j]
    for i in range(3):
        for j in range(2):
            if board[i * 3 + j] == board[i * 3 + j + 1]:
                total += c[i][j]
    return total


@lru_cache(maxsize=None)
def solve(board):
    turn = 9 - board.count(".")  # 置いた数
    if turn == 9:
        return score(board)
    mark = "o" if turn % 2 == 0 else "x"
    results = [solve(board[:i] + mark + board[i + 1:])
               for i in range(9) if board[i] == "."]
    return max(results) if mark == "o" else min(results)


naohiro = solve("." * 9)
total = sum(map(sum, b)) + sum(map(sum, c))
print(naohiro)
print(total - naohiro)
