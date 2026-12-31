# ABC274 B - Line Sensor

[問題ページ](https://atcoder.jp/contests/abc274/tasks/abc274_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列ごとに数える**

## 問題の要約

H×W のマス目の、列ごとの `#` の個数を、空白区切りで出力してください。

- H, W ≤ 1000

## 考え方

`zip(*C)` で列ごとの文字の集まりを取り出し、それぞれの `#` を数えます。

## 小さい例で確認

入力
```text
3 4
#..#
.#.#
.#.#
```

出力
```text
1 2 0 3
```

4 列目は 3 個です。

## コード

```python
H, W = map(int, input().split())
C = [input() for _ in range(H)]
print(*[col.count("#") for col in zip(*C)])
```

計算量：O(HW)

## 間違えやすいところ

- 行ごとではなく、列ごとです。

## 覚えておきたいこと

列を取り出すのは `zip(*C)`。
