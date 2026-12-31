# ABC222 B - Failing Grade

[問題ページ](https://atcoder.jp/contests/abc222/tasks/abc222_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：P より小さい人数**

## 問題の要約

N 人の点数のうち、P 点より低い人数を求めてください。

- N ≤ 10^5

## 考え方

1 人ずつくらべて数えます。

## 小さい例で確認

入力
```text
4 50
80 60 40 0
```

出力
```text
2
```

40 点と 0 点です。

## コード

```python
N, P = map(int, input().split())
print(sum(a < P for a in map(int, input().split())))
```

計算量：O(N)

## 間違えやすいところ

- ちょうど P 点の人は数えません。

## 覚えておきたいこと

「未満」は `<`。
