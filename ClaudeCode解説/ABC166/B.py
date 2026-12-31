N, K = map(int, input().split())
have = set()
for _ in range(K):
    d = int(input())
    have |= set(map(int, input().split()))
print(N - len(have))
