# ABC278 D - All Assign Point Add

[問題ページ](https://atcoder.jp/contests/abc278/tasks/abc278_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部を変える代わりに、基準の値を覚える**

## 問題の要約

数列 A に対して、「全部を x にする」「A_i に x を足す」「A_i を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

「全部を x にする」たびに N 個を書きかえると遅すぎます。

そこで、

- `base` = 最後に全部を変えたときの値
- `add[i]` = その後に A_i へ足した分（辞書）

を持ちます。すると、`A_i = base + add[i]` です。

全部を x にするときは、`base = x` として、辞書を**空にする**だけです。

最初は base = 0 とし、最初の A を辞書に入れておけば、特別扱いは必要ありません。

## 小さい例で確認

入力
```text
3
1 2 3
4
3 2
1 5
2 1 4
3 1
```

出力
```text
2
9
```

全部 5 になった後、1番目に 4 を足します。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
base = 0
add = {i: a for i, a in enumerate(A, 1)}
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        base = query[1]
        add = {}
    elif query[0] == 2:
        _, i, x = query
        add[i] = add.get(i, 0) + x
    else:
        print(base + add.get(query[1], 0))
```

計算量：O(N + Q)

## 間違えやすいところ

- 空にするとき `[0] * N` を作り直すと、毎回 N かかります。空の辞書なら、すぐに作れます。

## 覚えておきたいこと

「全部まとめて変える」操作は、**基準の値を1つ**変えて済ませる。
