import sys
input = sys.stdin.readline

N = int(input())
people = []
for i in range(1, N + 1):
    a, b = map(int, input().split())
    people.append((-(a * 10**20 // (a + b)), i))
people.sort()
print(*[i for _, i in people])
