def main():
    N, M = map(int, input().split())
    S = list(input())
    T = input()
    done = [False] * N

    def match(i):
        for j in range(M):
            if S[i + j] != "?" and S[i + j] != T[j]:
                return False
        return True

    stack = [i for i in range(N - M + 1) if match(i)]
    for i in stack:
        done[i] = True
    while stack:
        i = stack.pop()
        for j in range(i, i + M):
            S[j] = "?"
        for k in range(max(0, i - M + 1), min(N - M, i + M - 1) + 1):
            if not done[k] and match(k):
                done[k] = True
                stack.append(k)
    print("Yes" if all(c == "?" for c in S) else "No")


main()
