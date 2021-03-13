def powmod(A,B):
    res = 1
    mod = 10**9+7
    for _ in range(B):
        res = res*A%mod
    return res

N = int(input())

print((powmod(10,N)-powmod(9,N)-powmod(9,N)+powmod(8,N))%(10**9+7))
