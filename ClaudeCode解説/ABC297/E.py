def main():
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    S = [0]
    pointer = [0] * N
    candidate = A[:]  # S[pointer[i]] + A[i]
    for _ in range(K):
        x = min(candidate)
        S.append(x)
        for i in range(N):
            if candidate[i] == x:
                pointer[i] += 1
                candidate[i] = S[pointer[i]] + A[i]
    print(S[K])


main()
