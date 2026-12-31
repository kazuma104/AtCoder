# ABC391 A - Lucky Direction

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1文字ずつ反対にする**

## 問題の要約

方角（N, E, W, S, NE, NW, SE, SW）の反対の方角を出力してください。

## 考え方

N と S、E と W を入れかえるだけです。2 文字の方角も、1 文字ずつ変えれば正しくなります。

## 小さい例で確認

入力
```text
NE
```

出力
```text
SW
```

N → S、E → W です。

## コード

```python
print(input().translate(str.maketrans("NSEW", "SNWE")))
```

計算量：O(1)

## 間違えやすいところ

- `replace` を順に使うと、N → S → N ともどってしまいます。

## 覚えておきたいこと

同時の置きかえは `translate`。
