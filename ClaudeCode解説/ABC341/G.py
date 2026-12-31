N = int(input())
A = list(map(int, input().split()))
S = [0]
for a in A:
    S.append(S[-1] + a)
stack = [N]
ans = []
for i in range(N - 1, -1, -1):
    while len(stack) >= 2:
        a, b = stack[-1], stack[-2]
        # (S_a - S_i) / (a - i) <= (S_b - S_i) / (b - i) なら a はいらない
        if (S[a] - S[i]) * (b - i) <= (S[b] - S[i]) * (a - i):
            stack.pop()
        else:
            break
    a = stack[-1]
    ans.append((S[a] - S[i]) / (a - i))
    stack.append(i)
print("\n".join(map(str, reversed(ans))))
