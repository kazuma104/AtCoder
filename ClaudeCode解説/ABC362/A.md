# ABC362 A - Buy a Pen

[問題ページ](https://atcoder.jp/contests/abc362/tasks/abc362_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使えない色を除いた最小**

## 問題の要約

赤 R 円、緑 G 円、青 B 円のペンがあり、色 C は買えません。買えるペンの最小の値段を求めてください。

## 考え方

買えない色によって、残りの 2 つの最小を答えます。

## 小さい例で確認

入力
```text
20 30 10
Blue
```

出力
```text
20
```

赤と緑の安い方です。

## コード

```python
R, G, B = input().split()
C = input()
price = {"Red": int(R), "Green": int(G), "Blue": int(B)}
print(min(v for k, v in price.items() if k != C))
```

計算量：O(1)

## 間違えやすいところ

- 一番安いペンが、買えない色のことがあります。

## 覚えておきたいこと

名前と値の組は**辞書**。
