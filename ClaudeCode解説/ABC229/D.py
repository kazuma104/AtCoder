S = input()
K = int(input())
dots = [-1] + [i for i, c in enumerate(S) if c == "."] + [len(S)]
if len(dots) - 2 <= K:  # 全部変えられる
    print(len(S))
else:
    best = 0
    for i in range(len(dots) - K - 1):
        best = max(best, dots[i + K + 1] - dots[i] - 1)
    print(best)
