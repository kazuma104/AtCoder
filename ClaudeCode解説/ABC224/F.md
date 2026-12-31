# ABC224 F - Problem where +s Separate Digits

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の項の合計も持つ**

## 問題の要約

数字の列 S の間に、好きなだけ + を入れて式を作ります。全部の式の値の合計を求めてください（998244353 で割った余り）。

- |S| ≤ 2×10^5

## 考え方

左から1文字ずつ加えていきます。今までの全部の式について、次の3つを持ちます。

- `count` = 式の数
- `last` = **最後の項**の合計
- `total` = 式の値の合計

次の数字 d を加える方法は2つです。

- **+ を入れない**：最後の項が `x` → `10x + d` になる。値は `9x + d` 増える
- **+ を入れる**：最後の項は d になる。値は d 増える

だから

```
新しい total = (total + 9×last + d×count) + (total + d×count)
新しい last  = (10×last + d×count) + (d×count)
新しい count = 2 × count
```

## 小さい例で確認

入力
```text
123
```

出力
```text
168
```

123 + (12+3) + (1+23) + (1+2+3) = 123+15+24+6 = 168 です。

## コード

```python
S = input()
MOD = 998244353
count = 1
last = total = int(S[0])
for c in S[1:]:
    d = int(c)
    total = (2 * total + 9 * last + 2 * d * count) % MOD
    last = (10 * last + 2 * d * count) % MOD
    count = 2 * count % MOD
print(total)
```

計算量：O(|S|)

## 間違えやすいところ

- `total` を計算するときは、更新する前の `last` を使います。

## 覚えておきたいこと

全部の式の合計は、**「個数・最後の項・合計」**を一緒に更新する。
