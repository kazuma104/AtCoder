N = int(input())
K = int(input())
grid = "".join(input() for _ in range(N))

near = [0] * (N * N)  # 隣の白いマスの集合
for v in range(N * N):
    r, c = divmod(v, N)
    for a, b in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= a < N and 0 <= b < N and grid[a * N + b] == ".":
            near[v] |= 1 << (a * N + b)

shapes = {1 << v for v in range(N * N) if grid[v] == "."}
for _ in range(K - 1):
    bigger = set()
    for shape in shapes:
        around = 0  # 形の隣のマス
        rest = shape
        while rest:
            low = rest & -rest
            around |= near[low.bit_length() - 1]
            rest ^= low
        around &= ~shape
        while around:  # 1マスずつ加える
            low = around & -around
            bigger.add(shape | low)
            around ^= low
    shapes = bigger
print(len(shapes))
