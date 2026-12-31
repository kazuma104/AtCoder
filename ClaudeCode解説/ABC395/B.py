N = int(input())
for i in range(N):
    print("".join("#" if min(i, j, N - 1 - i, N - 1 - j) % 2 == 0 else "."
                  for j in range(N)))
