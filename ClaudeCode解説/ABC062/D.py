import heapq

N = int(input())
a = list(map(int, input().split()))


def largest_sums(values):
    # 最初の N, N+1, ..., 2N 個から、大きい方 N 個を選んだ合計
    heap = values[:N]
    heapq.heapify(heap)
    total = sum(heap)
    result = [total]
    for x in values[N:2 * N]:
        # x を入れて、一番小さいものを捨てる
        total += x - heapq.heappushpop(heap, x)
        result.append(total)
    return result


front = largest_sums(a)
back = largest_sums([-x for x in reversed(a)])  # 後半は符号を変える
back.reverse()
print(max(f + b for f, b in zip(front, back)))
