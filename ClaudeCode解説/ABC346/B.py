W, B = map(int, input().split())
S = "wbwbwwbwbwbw" * 20
n = W + B
print("Yes" if any(S[i:i + n].count("w") == W for i in range(12)) else "No")
