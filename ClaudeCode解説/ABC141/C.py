import sys
input = sys.stdin.readline

N, K, Q = map(int, input().split())
correct = [0] * (N + 1)
for _ in range(Q):
    correct[int(input())] += 1
for i in range(1, N + 1):
    print("Yes" if K - Q + correct[i] > 0 else "No")
