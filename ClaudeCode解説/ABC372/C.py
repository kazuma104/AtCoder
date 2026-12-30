import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = ["", ""] + list(input().strip()) + ["", ""]  # 端のために空の文字を置く
count = "".join(S).count("ABC")


def around(x):
    return sum(S[i] == "A" and S[i + 1] == "B" and S[i + 2] == "C" for i in range(x - 2, x + 1))


for _ in range(Q):
    x, c = input().split()
    x = int(x) + 1
    count -= around(x)
    S[x] = c
    count += around(x)
    print(count)
