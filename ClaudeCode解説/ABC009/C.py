from collections import Counter

N, K = map(int, input().split())
S = input()

unused = Counter(S)  # まだ T で使っていない文字
rest = Counter(S)  # S の、まだ見ていない部分の文字
T = []
diff = 0  # これまでの違いの数

for i in range(N):
    rest[S[i]] -= 1
    for c in sorted(unused):
        if unused[c] == 0:
            continue
        unused[c] -= 1  # c を置いてみる
        same = sum(min(unused[x], rest[x]) for x in unused)
        now = diff + (c != S[i])
        if now + (N - i - 1 - same) <= K:
            T.append(c)
            diff = now
            break
        unused[c] += 1  # 使えないので戻す

print("".join(T))
