N = int(input())
h = [0] + list(map(int, input().split()))
print(sum(max(0, h[i] - h[i - 1]) for i in range(1, N + 1)))
