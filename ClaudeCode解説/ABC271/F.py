from collections import Counter

N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]


def half(A):  # 左上から斜めの線まで。XOR の値ごとの道の数
    now = [Counter({A[0][0]: 1})]
    for s in range(1, N):
        following = [Counter() for _ in range(s + 1)]
        for i, table in enumerate(now):  # マス (i, s-1-i)
            for x, c in table.items():
                following[i][x ^ A[i][s - i]] += c  # 右へ
                following[i + 1][x ^ A[i + 1][s - 1 - i]] += c  # 下へ
        now = following
    return now


first = half(A)
flipped = [row[::-1] for row in A[::-1]]
second = half(flipped)
ans = 0
for i in range(N):
    j = N - 1 - i
    other = second[N - 1 - i]  # 逆から見た同じマス
    for x, c in first[i].items():
        ans += c * other.get(x ^ A[i][j], 0)  # A[i][j] は両方に入っているので 1 回消す
print(ans)
