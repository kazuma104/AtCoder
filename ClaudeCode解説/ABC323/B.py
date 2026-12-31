N = int(input())
P = sorted((-input().count("o"), i) for i in range(1, N + 1))
print(*[i for _, i in P])
