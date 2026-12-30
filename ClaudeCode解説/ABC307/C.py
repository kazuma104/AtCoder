def read():
    H, W = map(int, input().split())
    rows = [input() for _ in range(H)]
    return {(i, j) for i in range(H) for j in range(W) if rows[i][j] == "#"}


A, B, X = read(), read(), read()


def placements(P):  # X の中に入るずらし方
    result = []
    for di in range(-9, 10):
        for dj in range(-9, 10):
            Q = {(i + di, j + dj) for i, j in P}
            if Q <= X:
                result.append(Q)
    return result


PA, PB = placements(A), placements(B)
print("Yes" if any(a | b == X for a in PA for b in PB) else "No")
