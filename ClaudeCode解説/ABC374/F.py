def main():
    N, K, X = map(int, input().split())
    T = list(map(int, input().split()))
    total = [0]
    for t in T:
        total.append(total[-1] + t)
    state = [{} for _ in range(N + 1)]
    state[0][0] = 0
    for i in range(N):
        best = 1 << 100
        for day, cost in sorted(state[i].items()):
            if cost >= best:  # もっと早くて、不満度も小さい状態がある
                continue
            best = cost
            for j in range(i + 1, min(N, i + K) + 1):  # i+1 〜 j 番目を出す
                ship = max(day, T[j - 1])
                c = cost + ship * (j - i) - (total[j] - total[i])
                after = state[j]
                if c < after.get(ship + X, 1 << 100):
                    after[ship + X] = c
    print(min(state[N].values()))


main()
