N, R = map(int, input().split())
L = list(map(int, input().split()))
ans = 0
for doors in (L[:R], L[R:][::-1]):  # どちらも、外側から順に並べる
    if 0 in doors:
        k = doors.index(0)
        ans += sum(1 + d for d in doors[k:])
print(ans)
