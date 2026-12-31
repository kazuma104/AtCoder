import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, C, D = data[:3]
    X = data[3:]
    place = [0]  # 変わり目の場所
    rest = [2 * C]  # 変わり目の、残りの量
    small, large = [(0, 0)], [(0, 0)]
    low, high = [], []

    def cut(heap, amount):  # はしから amount だけ取り除き、最後の場所を返す
        while True:
            i = heap[0][1]
            if rest[i] == 0:
                heappop(heap)
            elif rest[i] >= amount:
                rest[i] -= amount
                return place[i]
            else:
                amount -= rest[i]
                rest[i] = 0
                heappop(heap)

    for x in X:
        i = len(place)
        place.append(x)
        rest.append(2 * D)
        heappush(small, (x, i))
        heappush(large, (-x, i))
        low.append(cut(small, D))
        high.append(cut(large, D))
    # 最後の関数の最小：左から C + D の所（D は、もう取り除いてある）
    a = cut(small, C)
    A = [0] * N
    for i in range(N - 1, -1, -1):
        if i < N - 1:
            a = min(max(a, low[i]), high[i])
        A[i] = a
    cost = 0
    now = 0
    for a, x in zip(A, X):
        cost += C * abs(a - now) + D * abs(a - x)
        now = a
    print(cost)
    print(*A)


main()
