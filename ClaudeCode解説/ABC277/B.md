# ABC277 B - Playing Cards Validation

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの条件を順に**

## 問題の要約

2 文字の文字列が N 個あります。次を全部満たすなら `Yes`、違えば `No` を出力してください。

- 1 文字目は `H, D, C, S` のどれか
- 2 文字目は `A, 2〜9, T, J, Q, K` のどれか
- 同じ文字列がない

## 考え方

使える文字を文字列にまとめ、`in` で調べます。同じものがないかは、集合の大きさで調べます。

## 小さい例で確認

入力
```text
4
H3
DA
D3
SK
```

出力
```text
Yes
```

3 つとも満たします。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
ok = len(set(S)) == N
for s in S:
    if s[0] not in "HDCS" or s[1] not in "A23456789TJQK":
        ok = False
print("Yes" if ok else "No")
```

計算量：O(N)

## 間違えやすいところ

- 10 は `T` で表すので、`1` や `0` は使えない文字です。

## 覚えておきたいこと

「どれかの文字」は `文字 in "候補の文字"`。
