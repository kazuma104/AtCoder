S = list(map(int, input().split()))
ok = S == sorted(S) and all(100 <= s <= 675 and s % 25 == 0 for s in S)
print("Yes" if ok else "No")
