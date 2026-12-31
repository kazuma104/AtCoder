A, B, K = map(int, input().split())
ans = set(range(A, min(A + K, B + 1))) | set(range(max(B - K + 1, A), B + 1))
for x in sorted(ans):
    print(x)
