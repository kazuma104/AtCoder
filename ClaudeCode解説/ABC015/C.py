N, K = map(int, input().split())

values = {0}  # ここまでの XOR としてあり得る値
for _ in range(N):
    T = list(map(int, input().split()))
    values = {v ^ t for v in values for t in T}

print("Found" if 0 in values else "Nothing")
