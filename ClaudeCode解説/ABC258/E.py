import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q, X = data[:3]
    W = data[3:3 + N]
    T = sum(W)
    laps, rest = divmod(X, T)
    count = [0] * N
    r = 0  # 場所 i から r-1 までを入れている
    weight = 0
    for i in range(N):
        while weight < rest:
            weight += W[r % N]
            r += 1
        count[i] = laps * N + (r - i)
        if r > i:
            weight -= W[i]
        else:
            r = i + 1  # rest が 0 のときは、何も入れない

    order = []  # 箱の始まりの場所を、順番に並べたもの
    when = [-1] * N
    v = 0
    while when[v] < 0:
        when[v] = len(order)
        order.append(v)
        v = (v + count[v]) % N
    start = when[v]  # ここから輪が始まる
    length = len(order) - start

    out = []
    for k in data[3 + N:]:
        k -= 1
        if k >= len(order):
            k = start + (k - start) % length
        out.append(count[order[k]])
    print("\n".join(map(str, out)))


main()
