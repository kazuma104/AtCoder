import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:1 + N]
    B = data[1 + N:]
    # デカルト木（一番大きい B が根）
    left = [-1] * N
    right = [-1] * N
    stack = []
    for i in range(N):
        last = -1
        while stack and B[stack[-1]] < B[i]:
            last = stack.pop()
        left[i] = last
        if stack:
            right[stack[-1]] = i
        stack.append(i)
    root = stack[0]
    order = [root]
    for v in order:
        if left[v] >= 0:
            order.append(left[v])
        if right[v] >= 0:
            order.append(right[v])

    heaps = [None] * N  # (折れ目の場所, 傾きの変化)
    for v in reversed(order):  # 子から先に
        total = 0  # 傾きの変化の合計 = 一番左の傾きの急さ
        heap = []
        for c in (left[v], right[v]):
            if c >= 0:
                total += B[c]
                other = heaps[c]
                heaps[c] = None
                if len(heap) < len(other):
                    heap, other = other, heap
                for item in other:
                    heappush(heap, item)
        while heap and heap[0][0] < A[v]:  # A より左の折れ目を捨てる
            total -= heappop(heap)[1]
        while total > B[v]:  # 急すぎる分を、左から削る
            x, d = heappop(heap)
            if total - d < B[v]:
                heappush(heap, (x, d - (total - B[v])))
                total = B[v]
            else:
                total -= d
        if total < B[v]:
            heappush(heap, (A[v], B[v] - total))
        heaps[v] = heap
    print(sum(x * d for x, d in heaps[root]))


main()
