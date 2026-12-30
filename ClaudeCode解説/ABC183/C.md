# ABC183 C - Travel

[問題ページ](https://atcoder.jp/contests/abc183/tasks/abc183_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順番を全部試す**

## 問題の要約

N 個の都市を全部ちょうど1回ずつ訪れ、都市 1 に戻ります。かかる時間がちょうど K になる順番は何通りですか。

- N ≤ 8

## 考え方

都市 1 は最初と最後に決まっているので、残りの N−1 個の順番を全部試します。最大でも `7!` = 5040 通りです。

`itertools.permutations` を使うと、並べ方を全部作れます。

## 小さい例で確認

入力
```text
3 6
0 1 2
1 0 3
2 3 0
```

出力
```text
2
```

1→2→3→1 も 1→3→2→1 も 1+3+2 = 6 です。

## コード

```python
from itertools import permutations

N, K = map(int, input().split())
T = [list(map(int, input().split())) for _ in range(N)]
count = 0
for order in permutations(range(1, N)):
    now = 0
    time = 0
    for city in order:
        time += T[now][city]
        now = city
    time += T[now][0]  # 都市 1 に戻る
    if time == K:
        count += 1
print(count)
```

計算量：O(N!)

## 間違えやすいところ

- 最後に都市 1 へ戻る時間を忘れないようにします。

## 覚えておきたいこと

N が 8 くらいなら、**順番を全部試せる**。
