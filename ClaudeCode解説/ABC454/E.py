T = int(input())
for _ in range(T):
    N, A, B = map(int, input().split())
    if N % 2 == 1 or (A + B) % 2 == 0:
        print("No")
        continue
    k = (A - 1) // 2  # 穴より上にある組の個数
    right, left = "R" * (N - 1), "L" * (N - 1)
    path = [(right + "D" + left + "D") * k]
    down = True  # 次の縦の動きが下か
    for j in range(1, N + 1):
        if j != B:
            path.append("D" if down else "U")
            down = not down
        if j < N:
            path.append("R")
    path.append(("D" + left + "D" + right) * (N // 2 - k - 1))
    print("Yes")
    print("".join(path))
