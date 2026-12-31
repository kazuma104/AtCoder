R, C = map(int, input().split())
B = [input() for _ in range(R)]
ans = [list(row) for row in B]
for i in range(R):
    for j in range(C):
        if B[i][j].isdigit():
            p = int(B[i][j])
            for x in range(R):
                for y in range(C):
                    if abs(x - i) + abs(y - j) <= p:
                        ans[x][y] = "."
for row in ans:
    print("".join(row))
