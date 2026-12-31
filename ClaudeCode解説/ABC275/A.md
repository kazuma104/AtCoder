# ABC275 A - Find Takahashi

[問題ページ](https://atcoder.jp/contests/abc275/tasks/abc275_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大の番号**

## 問題の要約

N 本の橋の高さ（全部違う）があります。一番高い橋の番号を求めてください。

## 考え方

`max(H)` で最大の値を、`H.index(最大)` でその場所を調べます。1 を足して、1 からの番号にします。

## 小さい例で確認

入力
```text
3
50 80 70
```

出力
```text
2
```

80 は 2 番目です。

## コード

```python
N = int(input())
H = list(map(int, input().split()))
print(H.index(max(H)) + 1)
```

計算量：O(N)

## 間違えやすいところ

- 高さではなく、番号を出力します。

## 覚えておきたいこと

最大の場所は `index(max(…))`。
