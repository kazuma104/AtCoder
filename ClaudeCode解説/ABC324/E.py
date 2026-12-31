import sys
input = sys.stdin.readline


def match(S, T):  # S の部分列で、T の先頭から何文字作れるか
    k = 0
    for c in S:
        if c == T[k]:
            k += 1
            if k == len(T):
                break
    return k


N, T = input().split()
reverse_T = T[::-1]
n = len(T)
front = []
count = [0] * (n + 2)  # back の値ごとの個数
for _ in range(int(N)):
    S = input().strip()
    front.append(match(S, T))
    count[match(S[::-1], reverse_T)] += 1
for k in range(n, -1, -1):  # k 以上の個数にする
    count[k] += count[k + 1]
print(sum(count[n - f] for f in front))
