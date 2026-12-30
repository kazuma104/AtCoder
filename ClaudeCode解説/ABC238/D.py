import sys
input = sys.stdin.readline

for _ in range(int(input())):
    a, s = map(int, input().split())
    r = s - 2 * a
    print("Yes" if r >= 0 and r & a == 0 else "No")
