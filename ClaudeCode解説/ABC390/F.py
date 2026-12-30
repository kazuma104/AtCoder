def main():
    N = int(input())
    A = list(map(int, input().split()))
    after = [0] * N  # 次に v+1 が出る場所
    last = [N] * (N + 2)
    for i in range(N - 1, -1, -1):
        after[i] = last[A[i] + 1]
        last[A[i]] = i
    last = [-1] * (N + 2)
    ans = 0
    for i, v in enumerate(A):
        ans += (i - max(last[v], last[v + 1])) * (after[i] - i)
        last[v] = i
    print(ans)


main()
