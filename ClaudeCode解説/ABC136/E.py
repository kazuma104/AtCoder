N, K = map(int, input().split())
A = list(map(int, input().split()))
total = sum(A)


def possible(d):
    r = sorted(a % d for a in A)
    c = sum(r) // d  # 増やす数の個数
    return sum(r[:N - c]) <= K


best = 1
i = 1
while i * i <= total:
    if total % i == 0:
        for d in (i, total // i):
            if d > best and possible(d):
                best = d
    i += 1
print(best)
