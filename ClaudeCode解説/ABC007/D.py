def count_ok(n):
    # 0 以上 n 未満で、4 も 9 も含まない数の個数
    digits = str(n)
    total = 0
    for i, ch in enumerate(digits):
        rest = len(digits) - i - 1  # 残りの桁数
        smaller = sum(1 for d in "01235678" if d < ch)
        total += smaller * 8**rest
        if ch in "49":  # これより先は必ず禁止された数になる
            break
    return total


A, B = map(int, input().split())
ok = count_ok(B + 1) - count_ok(A)
print((B - A + 1) - ok)
