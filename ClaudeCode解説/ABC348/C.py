import sys
input = sys.stdin.readline

worst = {}
for _ in range(int(input())):
    a, c = map(int, input().split())
    if c not in worst or a < worst[c]:
        worst[c] = a
print(max(worst.values()))
