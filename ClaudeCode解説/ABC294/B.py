T = ".ABCDEFGHIJKLMNOPQRSTUVWXYZ"
H, W = map(int, input().split())
for _ in range(H):
    print("".join(T[int(a)] for a in input().split()))
