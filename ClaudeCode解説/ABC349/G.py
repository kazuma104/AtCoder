import sys


def manacher(S):
    N = len(S)
    R = [0] * N
    c = r = 0  # 一番右まで届いた回文の中心と、右端
    for i in range(N):
        k = min(R[2 * c - i], r - i) if i < r else 0
        while i - k - 1 >= 0 and i + k + 1 < N and S[i - k - 1] == S[i + k + 1]:
            k += 1
        R[i] = k
        if i + k > r:
            c, r = i, i + k
    return R


def main():
    N = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))
    group = list(range(N))  # 同じ文字になる、一番左の場所
    r = 0
    for i in range(N):
        while r < i + A[i]:
            r += 1
            group[r] = group[2 * i - r]
        r = max(r, i)
    different = [[] for _ in range(N)]
    for i in range(N):
        a, b = i - A[i] - 1, i + A[i] + 1
        if a >= 0 and b < N:
            a, b = group[a], group[b]
            if a == b:
                print("No")
                return
            different[max(a, b)].append(min(a, b))
    S = [0] * N
    for i in range(N):
        if group[i] < i:
            S[i] = S[group[i]]
            continue
        used = {S[j] for j in different[i]}
        x = 1
        while x in used:
            x += 1
        S[i] = x
    if manacher(S) == A:
        print("Yes")
        print(*S)
    else:
        print("No")


main()
