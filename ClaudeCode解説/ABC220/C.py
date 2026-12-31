N = int(input())
A = list(map(int, input().split()))
X = int(input())
rounds, rest = divmod(X, sum(A))
count = rounds * N
for a in A:
    count += 1
    rest -= a
    if rest < 0:
        break
print(count)
