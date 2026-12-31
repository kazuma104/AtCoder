# ABC198 D - Send More Money

[問題ページ](https://atcoder.jp/contests/abc198/tasks/abc198_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：筆算のように下の桁から**

## 問題の要約

英小文字の文字列 S1, S2, S3 について、文字に違う数字を当てはめて `S1 + S2 = S3` を成り立たせてください（できなければ UNSOLVABLE）。

- 長さ ≤ 10

## 考え方

文字の種類が 10 を超えたら無理です。そうでなければ、数字の当てはめ方は最大 `10!` = 約363万通りです。

全部試すこともできますが、**筆算のように下の桁から**決めていくと、とても速くなります。

1桁ごとに、次の順で決めます。

1. S1 の文字の数字を決める（まだなら 0〜9 を試す）
2. S2 の文字の数字を決める
3. 足し算すると、S3 のその桁の数字は**自動的に決まる**。すでに違う数字になっていれば失敗

繰り上がりは次の桁へ渡します。最後の桁まで進み、繰り上がりが 0 なら成功です。

一番上の桁の文字は、0 にできません。

## 小さい例で確認

入力
```text
a
a
b
```

出力
```text
1
1
2
```

1 + 1 = 2 です。

## コード

```python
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
```

計算量：最悪でも O(10!) より少ない

## 間違えやすいところ

- 失敗したら、決めた数字を取り消してから次を試します。
- 1文字の文字列でも、正の整数なので 0 にはできません。

## 覚えておきたいこと

覆面算は、**下の桁から決めて、矛盾したらすぐ戻る**。
