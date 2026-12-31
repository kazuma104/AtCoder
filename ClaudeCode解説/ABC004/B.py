board = [input().split() for _ in range(4)]

for row in board[::-1]:  # 下の行から順に
    print(*row[::-1])  # 右から左へ
