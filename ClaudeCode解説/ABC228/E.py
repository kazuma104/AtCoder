N, K, M = map(int, input().split())
P = 998244353
if M % P == 0:
    print(0)
else:
    print(pow(M, pow(K, N, P - 1), P))
