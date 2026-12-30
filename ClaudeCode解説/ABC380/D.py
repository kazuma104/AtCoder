S = input()
input()
K = list(map(int, input().split()))
T = S.swapcase()
N = len(S)
ans = []
for k in K:
    b, r = divmod(k - 1, N)
    ans.append(T[r] if bin(b).count("1") % 2 == 1 else S[r])
print(*ans)
