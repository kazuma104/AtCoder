# ABC387 C - Snake Numbers

[問題ページ](https://atcoder.jp/contests/abc387/tasks/abc387_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭の数字で分けて、残りの桁を数える**

## 問題の要約

一番上の桁の数字が、他のどの桁の数字よりも大きい、10 以上の整数を「ヘビ数」といいます。L 以上 R 以下のヘビ数は何個ですか。

- R ≤ 10^18

## 考え方

`count(X)` = X 以下のヘビ数の個数、とすると、答えは `count(R) − count(L − 1)` です。

X が n 桁のとき、次の3つを足します。

1. **n 桁より短い**もの：先頭 d、残り k 桁は 0〜d−1 の d 通りずつなので、`d^k`
2. n 桁で、**先頭が X の先頭より小さい**もの：`d^{n−1}`
3. n 桁で、**先頭が X の先頭 f と同じ**もの：2桁目から順に X とくらべる。i 桁目で初めて X より小さくなるとすると、その桁は `min(X の数字, f)` 通り、残りは `f^{残りの桁数}` 通り。X の数字が f 以上になったら、そこで終わり

最後まで行けたら、X 自身もヘビ数なので、1 を足します。

## 小さい例で確認

入力
```text
97 210
```

出力
```text
6
```

97, 98, 100, 200, 201, 210 の6個です。

## コード

```python
def count(X):  # X 以下のヘビ数
    s = list(map(int, str(X)))
    n = len(s)
    f = s[0]
    total = 0
    for k in range(1, n - 1):  # 短いもの
        for d in range(1, 10):
            total += d**k
    if n == 1:
        return 0
    for d in range(1, f):
        total += d ** (n - 1)
    for i in range(1, n):
        total += min(s[i], f) * f ** (n - 1 - i)
        if s[i] >= f:
            return total
    return total + 1


L, R = map(int, input().split())
print(count(R) - count(L - 1))
```

計算量：O(桁数 × 10)

## 間違えやすいところ

- L = 10 のとき、L − 1 = 9 は1桁なので、0 を返すようにします。

## 覚えておきたいこと

「X 以下の個数」は、**X と初めて違う桁**で場合分けする（桁 DP）。
