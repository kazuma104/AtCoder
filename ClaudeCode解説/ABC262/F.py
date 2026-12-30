def main():
    N, K = map(int, input().split())
    P = list(map(int, input().split()))

    def smallest(sequence, free, budget):
        # 最初の free 個はただで消せる。ほかは 1 回ずつ、budget 回まで
        value = []
        cost = []
        for i, x in enumerate(sequence):
            while value and value[-1] > x and cost[-1] <= budget:
                value.pop()
                budget -= cost.pop()
            value.append(x)
            cost.append(0 if i < free else 1)
        # 余った分で、後ろから消す（1 つは残す）
        while len(value) > 1 and cost[-1] <= budget:
            value.pop()
            budget -= cost.pop()
        return value

    ans = smallest(P, 0, K)
    if K > 0:
        i = P.index(min(P[N - K:]))
        ans = min(ans, smallest(P[i:] + P[:i], N - i, K - (N - i)))
    print(*ans)


main()
