N = int(input())
P = list(map(int, input().split()))
i = N - 2
while P[i] < P[i + 1]:
    i -= 1
j = N - 1
while P[j] > P[i]:  # 後ろは小さい順なので、最初に見つかるものが一番大きい
    j -= 1
P[i], P[j] = P[j], P[i]
P[i + 1:] = P[i + 1:][::-1]
print(*P)
