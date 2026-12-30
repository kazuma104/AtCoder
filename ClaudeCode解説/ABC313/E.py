N = int(input())
S = input()
MOD = 998244353
if any(S[i] != "1" and S[i + 1] != "1" for i in range(N - 1)):
    print(-1)
else:
    T = 1
    for i in range(N - 2, -1, -1):
        T = (T * int(S[i + 1]) + 1) % MOD
    print((T - 1) % MOD)
