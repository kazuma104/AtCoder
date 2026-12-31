N, M = map(int, input().split())
S = set(input())
T = set(input())
for _ in range(int(input())):
    w = set(input())
    if w <= S and w <= T:
        print("Unknown")
    elif w <= S:
        print("Takahashi")
    else:
        print("Aoki")
