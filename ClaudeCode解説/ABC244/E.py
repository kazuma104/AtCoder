import sys
input = sys.stdin.readline


def main():
    N, M, K, S, T, X = map(int, input().split())
    MOD = 998244353
    graph = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
    even = [0] * (N + 1)
    odd = [0] * (N + 1)
    even[S] = 1
    for _ in range(K):
        new_even = [sum([even[u] for u in g]) % MOD for g in graph]
        new_odd = [sum([odd[u] for u in g]) % MOD for g in graph]
        # X に着いたら、偶奇が入れかわる
        new_even[X], new_odd[X] = new_odd[X], new_even[X]
        even, odd = new_even, new_odd
    print(even[T])


main()
