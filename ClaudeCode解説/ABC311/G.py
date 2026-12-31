import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]
    best = 0
    for t in range(N):
        low = [10**9] * M
        column = [0] * M  # 列ごとの合計
        for b in range(t, N):
            row = A[b]
            stack_low = [0]  # 小さい順に並ぶ最小値
            stack_sum = [0]  # その最小値で使える範囲の左端までの合計
            total = 0
            for j in range(M):
                x = row[j]
                column[j] += x
                if x < low[j]:
                    low[j] = x
                x = low[j]
                left = total
                while stack_low[-1] >= x:
                    y = stack_low.pop()
                    left = stack_sum.pop()
                    if y * (total - left) > best:
                        best = y * (total - left)
                stack_low.append(x)
                stack_sum.append(left)
                total += column[j]
            for y, left in zip(stack_low, stack_sum):
                if y * (total - left) > best:
                    best = y * (total - left)
    print(best)


main()
