N = int(input())
A = list(map(int, input().split()))

height = 0
humidai = 0
for i in range(N):
    height = max(height, A[i])
    humidai += height - A[i]

print(humidai)