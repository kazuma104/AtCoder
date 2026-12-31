import sys
input = sys.stdin.readline

N, K = map(int, input().split())
drugs = sorted(tuple(map(int, input().split())) for _ in range(N))
total = sum(b for a, b in drugs)
if total <= K:
    print(1)
else:
    for a, b in drugs:
        total -= b
        if total <= K:
            print(a + 1)
            break
