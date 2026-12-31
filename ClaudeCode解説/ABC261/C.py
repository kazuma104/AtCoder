import sys
input = sys.stdin.readline

count = {}
for _ in range(int(input())):
    s = input().strip()
    x = count.get(s, 0)
    print(s if x == 0 else f"{s}({x})")
    count[s] = x + 1
