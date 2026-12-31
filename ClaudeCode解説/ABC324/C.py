import sys
input = sys.stdin.readline


def common(s, t):  # 前から同じ文字が続く長さ
    count = 0
    for x, y in zip(s, t):
        if x != y:
            break
        count += 1
    return count


N, T = input().split()
reverse_T = T[::-1]
ans = []
for i in range(1, int(N) + 1):
    S = input().strip()
    if abs(len(S) - len(T)) > 1:
        continue
    a = common(S, T)
    b = common(S[::-1], reverse_T)
    if len(S) == len(T):
        ok = a + b >= len(S) - 1
    else:
        ok = a + b >= min(len(S), len(T))
    if ok:
        ans.append(i)
print(len(ans))
print(*ans)
