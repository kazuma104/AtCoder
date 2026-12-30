import numpy as np

N = int(input())
people = [tuple(map(int, input().split())) for _ in range(N)]
total = sum(b for a, b in people)
if total % 3 != 0:
    print(-1)
else:
    X = total // 3
    INF = 1000
    dp = np.full((X + 1, X + 1), INF, dtype=np.int64)
    dp[0, 0] = 0
    for a, b in people:
        new = dp + (a != 3)  # チーム 3 に入れる
        if b <= X:
            np.minimum(new[b:], dp[:X + 1 - b] + (a != 1), out=new[b:])
            np.minimum(new[:, b:], dp[:, :X + 1 - b] + (a != 2), out=new[:, b:])
        dp = new
    print(dp[X, X] if dp[X, X] < INF else -1)
