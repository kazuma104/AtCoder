n = int(input())
p = list(map(int, input().split()))
print(sum(sorted(p[i - 1:i + 2])[1] == p[i] for i in range(1, n - 1)))
