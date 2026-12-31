# ABC166 C - Peaks

[問題ページ](https://atcoder.jp/contests/abc166/tasks/abc166_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣と全部くらべる**

## 問題の要約

N 個の展望台と M 本の道があります。道でつながった全部の展望台より高い展望台（道がない場合も含む）は何個ありますか。

- N, M ≤ 10^5

## 考え方

最初は全部「良い展望台」だとしておきます。

道 (a, b) を1本ずつ見て、

- a が b 以下の高さなら、a は良くない
- b が a 以下の高さなら、b は良くない

と印を付けます。最後に、印の付いていないものを数えます。

## 小さい例で確認

入力
```text
3 2
5 3 5
1 2
2 3
```

出力
```text
2
```

1 と 3 が良い展望台です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
H = [0] + list(map(int, input().split()))
good = [True] * (N + 1)
for _ in range(M):
    a, b = map(int, input().split())
    if H[a] <= H[b]:
        good[a] = False
    if H[b] <= H[a]:
        good[b] = False
print(sum(good[1:]))
```

計算量：O(N + M)

## 間違えやすいところ

- 同じ高さのときは、**両方とも**良くありません。

## 覚えておきたいこと

「全部の隣より大きい」は、**辺を1本ずつ見て失格にする**。
