from math import comb

A, B, K = map(int, input().split())
answer = []
while A > 0 or B > 0:
    ways = comb(A - 1 + B, B) if A > 0 else 0  # a から始まる個数
    if K <= ways:
        answer.append("a")
        A -= 1
    else:
        answer.append("b")
        K -= ways
        B -= 1
print("".join(answer))
