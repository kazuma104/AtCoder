N = int(input())
A = [tuple(map(int, input().split())) for _ in range(N)]
B = [tuple(map(int, input().split())) for _ in range(N)]
ok = False
for _ in range(4):
    if all(a <= b for r, s in zip(A, B) for a, b in zip(r, s)):
        ok = True
    A = list(zip(*A[::-1]))
print("Yes" if ok else "No")
