N, A, B = map(int, input().split())
for i in range(N * A):
    print("".join("." if (i // A + j // B) % 2 == 0 else "#" for j in range(N * B)))
