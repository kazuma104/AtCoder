N = int(input())
A = list(map(int, input().split()))
parent = list(range(2 * 10**5 + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


count = 0
for i in range(N // 2):
    a, b = find(A[i]), find(A[N - 1 - i])
    if a != b:
        parent[a] = b
        count += 1
print(count)
