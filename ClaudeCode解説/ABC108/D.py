L = int(input())
n = L.bit_length() - 1  # 2^n <= L となる最大の n
N = n + 1

edges = []
for i in range(n):  # 0 ~ 2^n - 1 の道を作る
    edges.append((i + 1, i + 2, 0))
    edges.append((i + 1, i + 2, 1 << i))

base = 1 << n  # 次に作る道の長さ
for t in range(n):
    if L >> t & 1:
        edges.append((t + 1, N, base))
        base += 1 << t

print(N, len(edges))
for edge in edges:
    print(*edge)
