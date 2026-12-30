N, P, Q, R = map(int, input().split())
A = list(map(int, input().split()))
S = [0]
for a in A:
    S.append(S[-1] + a)
exist = set(S)
ok = any(s + P in exist and s + P + Q in exist and s + P + Q + R in exist for s in S)
print("Yes" if ok else "No")
