S = [input() for _ in range(3)]
LENGTH = max(map(len, S))
first = {s[0] for s in S}  # 0 にできない文字
digit = {}  # 文字 → 数字


def dfs(col, row, total):
    # 下から col 桁目の、row 番目の文字列を決める
    if col == LENGTH:
        return total == 0
    s = S[row]
    if row < 2:
        if col >= len(s):
            return dfs(col, row + 1, total)
        c = s[-1 - col]
        if c in digit:
            return dfs(col, row + 1, total + digit[c])
        for d in range(1 if c in first else 0, 10):
            if d not in digit.values():
                digit[c] = d
                if dfs(col, row + 1, total + d):
                    return True
                del digit[c]
        return False

    # S3 の数字は、足し算の結果で決まる
    need, carry = total % 10, total // 10
    if col >= len(s):
        return False
    c = s[-1 - col]
    if c in digit:
        return digit[c] == need and dfs(col + 1, 0, carry)
    if need in digit.values() or (need == 0 and c in first):
        return False
    digit[c] = need
    if dfs(col + 1, 0, carry):
        return True
    del digit[c]
    return False


if len(set("".join(S))) <= 10 and dfs(0, 0, 0):
    for s in S:
        print("".join(str(digit[c]) for c in s))
else:
    print("UNSOLVABLE")
