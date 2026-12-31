N, S = map(int, input().split())
T = [0] + list(map(int, input().split()))
print("Yes" if all(T[i + 1] - T[i] <= S for i in range(N)) else "No")
