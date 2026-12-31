# ABC300 B - Same Map in the RPG World

[問題ページ](https://atcoder.jp/contests/abc300/tasks/abc300_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ずらし方を全部試す**

## 問題の要約

H×W のマス目 A, B があります。A を上に s 回、左に t 回ずらして（はみ出した行や列は反対側に移る）、B と同じにできるなら `Yes`、できないなら `No` を出力してください。

- H, W ≤ 30

## 考え方

s は H 通り、t は W 通りなので、900 通りです。1 回の比較は 900 マスなので、全部で 81 万回です。

上に s 回：`A[s:] + A[:s]`、左に t 回：それぞれの行を `r[t:] + r[:t]` とします。

## 小さい例で確認

入力
```text
4 3
..#
...
.#.
...
#..
...
.#.
...
```

出力
```text
Yes
```

上に 2 回、左に 1 回ずらします。

## コード

```python
H, W = map(int, input().split())
A = [input() for _ in range(H)]
B = [input() for _ in range(H)]
ok = False
for s in range(H):
    X = A[s:] + A[:s]
    for t in range(W):
        if [r[t:] + r[:t] for r in X] == B:
            ok = True
print("Yes" if ok else "No")
```

計算量：O(H² W²)

## 間違えやすいところ

- 縦だけ、横だけではなく、両方の組み合わせを試します。

## 覚えておきたいこと

輪のようにずらすのは `x[s:] + x[:s]`。
