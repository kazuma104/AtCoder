N = int(input())
A = list(map(int, input().split()))
depth = [0] * (2 * N + 2)
for i, a in enumerate(A, 1):
    depth[2 * i] = depth[2 * i + 1] = depth[a] + 1
print("\n".join(map(str, depth[1:])))
