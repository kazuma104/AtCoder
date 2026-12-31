# ABC460 A - Mod While Positive

[問題ページ](https://atcoder.jp/contests/abc460/tasks/abc460_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 になるまでくり返す**

## 問題の要約

M が 0 でない間、M を「N を M で割った余り」に変えます。何回行うか求めてください。

## 考え方

`while` で、書かれた通りにくり返します。余りは M より小さいので、必ずいつか 0 になります。

## 小さい例で確認

入力
```text
20 6
```

出力
```text
2
```

6 → 20 % 6 = 2 → 0 です。

## コード

```python
N, M = map(int, input().split())
ans = 0
while M != 0:
    M = N % M
    ans += 1
print(ans)
```

計算量：O(M)

## 間違えやすいところ

- 変わるのは M だけで、N はずっと同じです。最大公約数の計算とは違います。

## 覚えておきたいこと

回数が分からないくり返しは `while`。
