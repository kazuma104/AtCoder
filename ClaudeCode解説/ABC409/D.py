for _ in range(int(input())):
    N = int(input())
    S = input()
    i = 0
    while i < N - 1 and S[i] <= S[i + 1]:
        i += 1
    if i == N - 1:
        print(S)
        continue
    j = i + 1
    while j < N and S[j] <= S[i]:
        j += 1
    print(S[:i] + S[i + 1:j] + S[i] + S[j:])
