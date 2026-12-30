N, A, B = map(int, input().split())
S = input()
# 後ろに、とても遠い場所を付けておく
a = [i for i in range(N) if S[i] == "a"] + [N] * (N + 1)
b = [i for i in range(N) if S[i] == "b"] + [N] * (N + 1)
i = j = 0  # l より左にある a の個数と b の個数
ans = 0
for l in range(N):
    ans += max(0, b[j + B - 1] - a[i + A - 1])
    if S[l] == "a":
        i += 1
    else:
        j += 1
print(ans)
