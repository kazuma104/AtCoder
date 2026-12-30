import sys
input = sys.stdin.readline

N = int(input())
a = [int(input()) for _ in range(N)]

number = {x: i for i, x in enumerate(sorted(set(a)))}
for x in a:
    print(number[x])
