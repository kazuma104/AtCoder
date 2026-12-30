import sys
input = sys.stdin.readline

S = input().strip()
for _ in range(int(input())):
    t, k = map(int, input().split())
    k -= 1
    add = 0
    while t > 0 and k > 0:
        add += k % 2 + 1
        k //= 2
        t -= 1
    c = "ABC".index(S[k]) + add + t  # 残りの t 回は全部左側
    print("ABC"[c % 3])
