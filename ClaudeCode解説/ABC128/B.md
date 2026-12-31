# ABC128 B - Guidebook

[問題ページ](https://atcoder.jp/contests/abc128/tasks/abc128_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの基準で並べる**

## 問題の要約

N 個のレストランの、市の名前と点数があります。市の名前の辞書順、同じ市なら点数の高い順に、レストランの番号を出力してください。

## 考え方

`(市の名前, −点数, 番号)` の組を作って並べ替えます。組は、1 つ目から順にくらべられます。

点数は大きい順にしたいので、**マイナスをつけて**、小さい順と逆にします。

## 小さい例で確認

入力
```text
3
khabarovsk 20
moscow 10
khabarovsk 50
```

出力
```text
3
1
2
```

khabarovsk の 50 点、20 点、moscow の順です。

## コード

```python
N = int(input())
R = []
for i in range(1, N + 1):
    S, P = input().split()
    R.append((S, -int(P), i))
R.sort()
for S, P, i in R:
    print(i)
```

計算量：O(N log N)

## 間違えやすいところ

- 点数を文字列のままにすると、`"100"` が `"20"` より小さくなります。

## 覚えておきたいこと

「大きい順」をまぜたいときは、**マイナスをつけて**並べる。
