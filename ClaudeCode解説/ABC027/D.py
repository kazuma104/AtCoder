S = input()

values = []  # 各 M の価値
value = 0  # 後ろの「+」の個数 - 「-」の個数
for ch in reversed(S):
    if ch == "+":
        value += 1
    elif ch == "-":
        value -= 1
    else:
        values.append(value)

values.sort()
half = len(values) // 2
print(sum(values[half:]) - sum(values[:half]))
