N = int(input())
S1 = input()
S2 = input()
MOD = 10**9 + 7

ans = 1
before = ""  # 前の並び（"縦" か "横"）
i = 0
while i < N:
    now = "縦" if S1[i] == S2[i] else "横"
    if before == "":
        ans = 3 if now == "縦" else 6
    elif before == "縦":
        ans *= 2
    elif now == "横":  # 横 → 横
        ans *= 3
    # 横 → 縦 は 1 通りなので、そのまま
    ans %= MOD
    before = now
    i += 1 if now == "縦" else 2
print(ans)
