# ABC066 C - pushpush

[問題ページ](https://atcoder.jp/contests/abc066/tasks/arc077_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両端キュー**

## 問題の要約

空の列 b に、「a の次の要素を末尾に追加し、b を逆順にする」操作を n 回行います。最後の b を求めてください。

- n ≤ 2×10^5

## 考え方

本当に毎回逆順にすると O(n²) で間に合いません。

逆順にする代わりに、「**次は反対側に追加する**」と考えます。末尾に追加、先頭に追加、末尾に追加……と交互になります。

両端に追加できる `deque` を使い、最後に、逆順の回数が奇数なら1回だけ本当に逆順にします。

## 小さい例で確認

入力
```text
3
1 2 3
```

出力
```text
3 1 2
```

[1] → 先頭に2で [2,1] → 末尾に3で [2,1,3]。3回は奇数なので逆順にして 3 1 2 です。

## コード

```python
from collections import deque

n = int(input())
a = input().split()

b = deque()
for i, x in enumerate(a):
    if i % 2 == 0:
        b.append(x)
    else:
        b.appendleft(x)
if n % 2 == 1:
    b.reverse()
print(*b)
```

計算量：O(n)

## 間違えやすいところ

- 普通のリストで `insert(0, x)` を使うと、1回に O(n) かかります。

## 覚えておきたいこと

「逆順にする」は、本当に逆にせず**向きだけ覚える**。
