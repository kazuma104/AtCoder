N, M, K = map(int, input().split())
H = sorted(map(int, input().split()))[:K]
B = sorted(map(int, input().split()))[-K:]
print("Yes" if all(h <= b for h, b in zip(H, B)) else "No")
