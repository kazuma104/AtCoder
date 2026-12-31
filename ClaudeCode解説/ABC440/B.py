N = int(input())
T = list(map(int, input().split()))
print(*sorted(range(1, N + 1), key=lambda i: T[i - 1])[:3])
