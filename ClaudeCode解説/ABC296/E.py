N = int(input())
A = [int(a) - 1 for a in input().split()]
indegree = [0] * N
for a in A:
    indegree[a] += 1
queue = [v for v in range(N) if indegree[v] == 0]
for v in queue:
    a = A[v]
    indegree[a] -= 1
    if indegree[a] == 0:
        queue.append(a)
print(N - len(queue))
