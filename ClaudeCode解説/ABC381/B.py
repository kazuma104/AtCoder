S = input()
n = len(S)
ok = (n % 2 == 0
      and all(S[i] == S[i + 1] for i in range(0, n, 2))
      and all(S.count(c) == 2 for c in S))
print("Yes" if ok else "No")
