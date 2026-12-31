# ABC331 B - Buy One Carton of Milk

[問題ページ](https://atcoder.jp/contests/abc331/tasks/abc331_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：パックの数を全部試す**

## 問題の要約

卵は 6 個 S 円、8 個 M 円、12 個 L 円で買えます。N 個以上買う最小の金額を求めてください。

- N ≤ 100

## 考え方

それぞれのパックは、多くても 17 個、13 個、9 個で足ります。組み合わせは 3000 通りくらいなので、全部試します。

## 小さい例で確認

入力
```text
16 120 150 200
```

出力
```text
300
```

8 個入りを 2 つです。

## コード

```python
N, S, M, L = map(int, input().split())
best = 10 ** 9
for a in range(18):
    for b in range(14):
        for c in range(10):
            if 6 * a + 8 * b + 12 * c >= N:
                best = min(best, a * S + b * M + c * L)
print(best)
```

計算量：O(N³ ÷ 576)

## 間違えやすいところ

- ちょうど N 個でなくても、多くてもかまいません。

## 覚えておきたいこと

種類が少なければ、**個数の組を全部試す**。
