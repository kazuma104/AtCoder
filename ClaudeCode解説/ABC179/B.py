N = int(input())
run = 0
ok = False
for _ in range(N):
    a, b = input().split()
    run = run + 1 if a == b else 0
    if run >= 3:
        ok = True
print("Yes" if ok else "No")
