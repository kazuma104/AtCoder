N = int(input())
A = list(map(int, input().split()))

rain = [sum(A[0::2]) - sum(A[1::2])]
for a in A[:-1]:
    rain.append(2 * a - rain[-1])
print(*rain)
