S = input()
gaps = len(S) - 1  # 文字の間の数

ans = 0
for bits in range(1 << gaps):
    formula = S[0]
    for i in range(gaps):
        if bits >> i & 1:
            formula += "+"
        formula += S[i + 1]
    ans += sum(map(int, formula.split("+")))
print(ans)
