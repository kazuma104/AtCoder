# ABC438 B - Substring 2

[問題ページ](https://atcoder.jp/contests/abc438/tasks/abc438_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重ねる場所ごとに合計する**

## 問題の要約

数字の文字列 S（長さ N）と T（長さ M）があります。T の 1 文字を 1 増やす（9 は 0 になる）のが 1 回です。T を S の続いた一部分と同じにする、最小の回数を求めてください。

- N ≤ 100

## 考え方

重ねる場所を全部試します。t を s にする回数は、輪になっているので `(s − t) % 10` です。合計の最小が答えです。

## 小さい例で確認

入力
```text
5 2
12345
22
```

出力
```text
1
```

`23` にするのが一番少ないです。

## コード

```python
N, M = map(int, input().split())
S = list(map(int, input()))
T = list(map(int, input()))
print(min(sum((S[i + j] - T[j]) % 10 for j in range(M)) for i in range(N - M + 1)))
```

計算量：O(NM)

## 間違えやすいところ

- 減らすことはできません。3 を 2 にするには 9 回かかります。

## 覚えておきたいこと

輪の数字を進める回数は `(行き先 − 今) % 10`。
