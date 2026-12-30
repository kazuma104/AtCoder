from collections import defaultdict

N = int(input())
MOD = 10**9 + 7


def ok(s):
    # s は4文字。禁止の形がなければ True
    if "AGC" in s or "GAC" in s or "ACG" in s:
        return False
    if s[0] == "A" and s[3] == "C" and "G" in (s[1], s[2]):  # AG?C と A?GC
        return False
    return True


dp = {"TTT": 1}  # dp[最後の3文字] = 個数
for _ in range(N):
    new = defaultdict(int)
    for last, count in dp.items():
        for c in "ACGT":
            if ok(last + c):
                new[last[1:] + c] += count
    dp = {key: value % MOD for key, value in new.items()}
print(sum(dp.values()) % MOD)
