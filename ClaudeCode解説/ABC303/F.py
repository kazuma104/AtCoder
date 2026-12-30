import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, H = data[0], data[1]
    spells = sorted(zip(data[2::2], data[3::2]))
    largest = [0] * (N + 1)  # i 番目以後の d の最大
    for i in range(N - 1, -1, -1):
        largest[i] = max(largest[i + 1], spells[i][1])
    P = 0
    done = 0  # 今まで考えた k
    for i in range(N):
        t, d = spells[i]
        D = largest[i]
        if t > done:
            # best(k) = P の部分（k * D <= P）
            end = min(t, P // D)
            if end > done:
                need = (H + P - 1) // P
                if need <= end - done:
                    print(done + need)
                    return
                H -= P * (end - done)
                done = end
            # best(k) = k * D の部分
            if t > done:
                total = D * (t * (t + 1) - done * (done + 1)) // 2
                if total >= H:
                    low, high = done, t
                    while high - low > 1:
                        mid = (low + high) // 2
                        if D * (mid * (mid + 1) - done * (done + 1)) // 2 >= H:
                            high = mid
                        else:
                            low = mid
                    print(high)
                    return
                H -= total
                done = t
        P = max(P, t * d)
    print(done + (H + P - 1) // P)


main()
