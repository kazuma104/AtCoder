N, L, R = map(int, input().split())
A = list(range(N + 1))
x = 1
first = 1  # (x, x+1) が何番目か
# L が入っている x まで進む
while first + (N - x) <= L:
    first += N - x
    x += 1


def do(x, start, end):  # x の組のうち、start 〜 end 番目だけを行う
    for k in range(max(start, L), min(end, R) + 1):
        y = x + 1 + (k - start)
        A[x], A[y] = A[y], A[x]


do(x, first, first + N - x - 1)  # 最初の x（途中から）
first += N - x
x += 1
begin = x
while x < N and first + (N - x) - 1 <= R:  # 全部行う x を数える
    first += N - x
    x += 1
m = x - begin
if m > 0:
    A[begin:] = A[N - m + 1:][::-1] + A[begin:N - m + 1]
if x < N:
    do(x, first, first + N - x - 1)  # 最後の x（途中まで）
print(*A[1:])
