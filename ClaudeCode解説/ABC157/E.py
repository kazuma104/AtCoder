import sys
input = sys.stdin.readline

N = int(input())
S = input().strip()

SIZE = 1
while SIZE < N:
    SIZE *= 2
tree = [0] * (2 * SIZE)
for i, c in enumerate(S):
    tree[SIZE + i] = 1 << (ord(c) - 97)
for i in range(SIZE - 1, 0, -1):
    tree[i] = tree[2 * i] | tree[2 * i + 1]

for _ in range(int(input())):
    kind, x, y = input().split()
    if kind == "1":
        i = SIZE + int(x) - 1
        tree[i] = 1 << (ord(y) - 97)
        i //= 2
        while i > 0:  # 上に向かって計算し直す
            tree[i] = tree[2 * i] | tree[2 * i + 1]
            i //= 2
    else:
        l = SIZE + int(x) - 1
        r = SIZE + int(y)  # r は含まない
        result = 0
        while l < r:
            if l % 2 == 1:
                result |= tree[l]
                l += 1
            if r % 2 == 1:
                r -= 1
                result |= tree[r]
            l //= 2
            r //= 2
        print(bin(result).count("1"))
