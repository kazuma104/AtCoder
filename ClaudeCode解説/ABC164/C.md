# ABC164 C - gacha

[問題ページ](https://atcoder.jp/contests/abc164/tasks/abc164_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類を数える**

## 問題の要約

N 個の景品の名前があります。何種類ありますか。

## 考え方

`set`（集合）に入れると、同じ名前は1つにまとまります。集合の大きさが答えです。

## 小さい例で確認

入力
```text
3
apple
orange
apple
```

出力
```text
2
```

apple と orange の2種類です。

## コード

```python
import sys

N, *names = sys.stdin.read().split()
print(len(set(names)))
```

計算量：O(N)

## 間違えやすいところ

- リストに「もう入っているか」を毎回調べると、O(N²) で遅くなります。

## 覚えておきたいこと

種類の数は**集合の大きさ**。
