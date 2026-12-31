H, W, N = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
B = {int(input()) for _ in range(N)}
print(max(sum(a in B for a in r) for r in A))
