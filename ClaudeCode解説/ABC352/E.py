import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    operations = []
    for _ in range(M):
        _, c = map(int, input().split())
        operations.append((c, list(map(int, input().split()))))
    operations.sort(key=lambda x: x[0])
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    rest = N - 1  # あと何本必要か
    total = 0
    for c, A in operations:
        a = find(A[0])
        for v in A[1:]:
            b = find(v)
            if a != b:
                parent[b] = a
                total += c
                rest -= 1
    print(total if rest == 0 else -1)


main()
