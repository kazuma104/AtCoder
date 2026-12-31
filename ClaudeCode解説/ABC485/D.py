N = int(input())
S = input()
p = max(S.find(c) for c in "ABC") + 1  # 1 つ目の部分に必要な文字数
q = min(S.rfind(c) for c in "ABC")  # 2 つ目の部分は q 文字目まで
last = {"A": 0, "B": 0, "C": 0}  # 最後の場所（1 から数える）
ans = 0
if min(S.find(c) for c in "ABC") >= 0:
    for j in range(1, q + 1):
        last[S[j - 1]] = j
        ans += max(0, min(last.values()) - p)
print(ans)
