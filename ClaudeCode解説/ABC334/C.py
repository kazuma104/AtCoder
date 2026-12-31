N, K = map(int, input().split())
A = list(map(int, input().split()))
if K % 2 == 0:
    print(sum(A[i + 1] - A[i] for i in range(0, K, 2)))
else:
    # 先頭を余らせたときから始めて、余らせる場所を 2 つずつ右へ動かす
    now = sum(A[i + 1] - A[i] for i in range(1, K, 2))
    best = now
    for i in range(0, K - 1, 2):
        now -= A[i + 2] - A[i + 1]
        now += A[i + 1] - A[i]
        best = min(best, now)
    print(best)
