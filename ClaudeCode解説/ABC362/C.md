# ABC362 C - Sum = 0

[問題ページ](https://atcoder.jp/contests/abc362/tasks/abc362_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部最小にしてから、足りない分を足す**

## 問題の要約

N 個の範囲 [L_i, R_i] から、整数 X_i を1つずつ選んで、合計を 0 にできるか判定し、できるなら1つ答えてください。

- N ≤ 2×10^5

## 考え方

合計は、`Σ L_i` から `Σ R_i` までの、どの整数にもできます（1つずつ増やしていけるため）。だから、`Σ L_i ≤ 0 ≤ Σ R_i` なら作れます。

作り方は、まず全部を L_i にします。足りない分 `need = −Σ L_i` を、前から順に、増やせるだけ（`R_i − L_i` まで）増やしていきます。need が 0 になったら終わりです。

## 小さい例で確認

入力
```text
3
3 5
-4 1
-2 3
```

出力
```text
（省略）答えは何通りもあります。
```

3, −4, −2 の合計は −3 なので、あと3増やします。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
ranges = [tuple(map(int, input().split())) for _ in range(N)]
if sum(l for l, r in ranges) <= 0 <= sum(r for l, r in ranges):
    need = -sum(l for l, r in ranges)
    X = []
    for l, r in ranges:
        add = min(need, r - l)
        X.append(l + add)
        need -= add
    print("Yes")
    print(*X)
else:
    print("No")
```

計算量：O(N)

## 間違えやすいところ

- L_i がプラスで、X_i = 0 を選べない範囲もあります。

## 覚えておきたいこと

合計をぴったりにするには、**最小から始めて、余裕のある所で足す**。
