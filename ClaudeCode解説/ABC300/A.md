# ABC300 A - N-choice question

[問題ページ](https://atcoder.jp/contests/abc300/tasks/abc300_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：答えの番号を探す**

## 問題の要約

N 個の選択肢 C_i の中で、`A + B` と同じものの番号を求めてください。

## 考え方

`index` で場所を探し、1 を足します。

## 小さい例で確認

入力
```text
3 125 175
200 300 400
```

出力
```text
2
```

300 は 2 番目です。

## コード

```python
N, A, B = map(int, input().split())
C = list(map(int, input().split()))
print(C.index(A + B) + 1)
```

計算量：O(N)

## 間違えやすいところ

- 答えは値ではなく番号です。

## 覚えておきたいこと

値の場所は `index`。
