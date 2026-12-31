# ABC261 B - Tournament Result

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：正しい組を表にする**

## 問題の要約

N 人の総当たり戦の表があります（W 勝ち、L 負け、D 引き分け）。i 対 j と j 対 i の結果がおかしくないなら `correct`、おかしいところがあれば `incorrect` を出力してください。

- N ≤ 1000

## 考え方

正しい組は、(W, L), (L, W), (D, D) だけです。全部の i < j について、2 つの文字をつなげたものが `WL`, `LW`, `DD` のどれかを調べます。約 50 万組です。

## 小さい例で確認

入力
```text
4
-WWW
L-DD
LD-W
LDW-
```

出力
```text
incorrect
```

3 と 4 が、どちらも勝ちになっています。

## コード

```python
N = int(input())
A = [input() for _ in range(N)]
ok = True
for i in range(N):
    for j in range(i):
        if A[i][j] + A[j][i] not in ("WL", "LW", "DD"):
            ok = False
print("correct" if ok else "incorrect")
```

計算量：O(N²)

## 間違えやすいところ

- 自分自身（`-`）の場所は調べません。

## 覚えておきたいこと

許される組を**書き出しておく**。
