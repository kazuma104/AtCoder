N = int(input())
A = list(map(int, input().split()))
n = min(N, 8)
found = {}  # 余り → 選び方
answer = None
for s in range(1, 1 << n):
    chosen = [i + 1 for i in range(n) if s >> i & 1]
    r = sum(A[i - 1] for i in chosen) % 200
    if r in found:
        answer = (found[r], chosen)
        break
    found[r] = chosen

if answer:
    print("Yes")
    for chosen in answer:
        print(len(chosen), *chosen)
else:
    print("No")
