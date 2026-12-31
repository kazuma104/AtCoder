def main():
    N, K = map(int, input().split())
    S = input()
    letters = sorted(set(S))
    rest = [S.count(c) for c in letters]
    M = len(letters)
    word = [0] * N
    half = K // 2

    def dfs(n):  # n 文字決めたところ
        if n >= K:
            for i in range(half):
                if word[n - K + i] != word[n - 1 - i]:
                    break
            else:
                return 0  # 最後の K 文字が回文
        if n == N:
            return 1
        total = 0
        for c in range(M):
            if rest[c]:
                rest[c] -= 1
                word[n] = c
                total += dfs(n + 1)
                rest[c] += 1
        return total

    memo = {}  # 先頭の文字の個数 -> 結果
    ans = 0
    for c in range(M):
        x = rest[c]
        if x not in memo:
            rest[c] -= 1
            word[0] = c
            memo[x] = dfs(1)
            rest[c] += 1
        ans += memo[x]
    print(ans)


main()
