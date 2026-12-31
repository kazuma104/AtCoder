N = int(input())
P = list(map(int, input().split()))
print("Yes" if all((p - 1) // 10 == i // 10 for i, p in enumerate(P)) else "No")
