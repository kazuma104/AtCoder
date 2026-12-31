# ABC298 D - Writing a Numeral

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前と後ろの桁を変える**

## 問題の要約

最初は S = 1 です。「後ろに数字 x を付ける」「先頭の数字を消す」「S を 998244353 で割った余りを答える」を Q 回行ってください。

- Q ≤ 6×10^5

## 考え方

S の値を mod で持ったまま更新します。

- 後ろに x を付ける：`値 = 値 × 10 + x`
- 先頭の数字 d を消す：`値 = 値 − d × 10^(桁数 − 1)`

先頭の数字が何かを知るために、数字の列を**キュー**（deque）で持ちます。10 のべき乗は、先に全部計算しておきます。

## 小さい例で確認

入力
```text
4
3
1 2
2
3
```

出力
```text
1
2
```

1 → 12 → 2 です。

## コード

```python
import sys
from collections import deque


def main():
    MOD = 998244353
    data = sys.stdin.read().split("\n")
    Q = int(data[0])
    power = [1] * (Q + 2)
    for i in range(1, Q + 2):
        power[i] = power[i - 1] * 10 % MOD
    S = deque([1])
    value = 1
    out = []
    for q in range(1, Q + 1):
        t = data[q][0]
        if t == "1":
            x = int(data[q][2])
            S.append(x)
            value = (value * 10 + x) % MOD
        elif t == "2":
            d = S.popleft()
            value = (value - d * power[len(S)]) % MOD
        else:
            out.append(value)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q)

## 間違えやすいところ

- 引き算の後も余りをとって、マイナスにならないようにします（Python の % は 0 以上になる）。

## 覚えておきたいこと

大きな数の桁を変えるときは、**余りのまま、変わった分だけ**計算する。
