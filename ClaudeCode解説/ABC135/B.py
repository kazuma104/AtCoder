N = int(input())
p = list(map(int, input().split()))
bad = sum(p[i] != i + 1 for i in range(N))
print("YES" if bad <= 2 else "NO")
