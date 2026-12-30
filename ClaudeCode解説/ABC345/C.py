S = input()
N = len(S)
ans = N * (N - 1) // 2
same = 0
for c in set(S):
    k = S.count(c)
    same += k * (k - 1) // 2
print(ans - same + (1 if same > 0 else 0))
