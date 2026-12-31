N, *A = map(int, open(0).read().split())
S = A[0] + A[1]
X = 0
for a in A[2:]:
    X ^= a


def solve():
    D = S - X
    if D < 0 or D % 2 == 1:
        return -1
    D //= 2  # a and b
    if D & X or D > A[0]:
        return -1
    a = D
    for k in range(60, -1, -1):  # 大きい桁から a に加える
        bit = 1 << k
        if X & bit and a + bit <= A[0]:
            a += bit
    if a == 0:
        return -1
    return A[0] - a


print(solve())
