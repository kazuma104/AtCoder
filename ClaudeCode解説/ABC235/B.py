N = int(input())
H = list(map(int, input().split()))
i = 0
while i + 1 < N and H[i + 1] > H[i]:
    i += 1
print(H[i])
