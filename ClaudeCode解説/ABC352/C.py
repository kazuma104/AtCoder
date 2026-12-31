import sys
input = sys.stdin.readline

N = int(input())
total = 0
head = 0
for _ in range(N):
    a, b = map(int, input().split())
    total += a
    head = max(head, b - a)
print(total + head)
