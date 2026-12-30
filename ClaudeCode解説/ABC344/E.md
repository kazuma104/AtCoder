# ABC344 E - Insert or Erase

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前と後ろの相手だけを覚える**

## 問題の要約

数列 A に対して、「要素 x のすぐ後ろに y を入れる」「要素 x を取り除く」を Q 回行った後の A を答えてください。要素は全部違います。

- N, Q ≤ 2×10^5

## 考え方

普通のリストだと、途中に入れたり取り除いたりするたびに、後ろの全部がずれて、時間がかかります。

そこで、それぞれの要素の「**次の要素**」と「**前の要素**」だけを、辞書に覚えておきます（双方向リスト）。

- x の後ろに y を入れる：x の次を y、y の次を（x の元の次）にし、前も同じように直す
- x を取り除く：x の前と x の次を、直接つなぐ

どちらも O(1) です。先頭と末尾に、番兵（ばんぺい）として 0 と −1 を置いておくと、端の特別な処理がいりません。

## 小さい例で確認

入力
```text
4
2 1 4 3
4
2 1
1 4 5
2 2
1 5 1
```

出力
```text
4 5 1 3
```

2 4 3 → 2 4 5 3 → 4 5 3 → 4 5 1 3 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
A = [0] + list(map(int, input().split())) + [-1]
after = {}
before = {}
for a, b in zip(A, A[1:]):
    after[a] = b
    before[b] = a
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        x, y = q[1], q[2]
        z = after[x]
        after[x] = y
        after[y] = z
        before[y] = x
        before[z] = y
    else:
        x = q[1]
        p, z = before[x], after[x]
        after[p] = z
        before[z] = p
ans = []
x = after[0]
while x != -1:
    ans.append(x)
    x = after[x]
print(*ans)
```

計算量：O(N + Q)

## 間違えやすいところ

- 前の情報も持っておかないと、x を取り除くときに、前の要素が分かりません。

## 覚えておきたいこと

途中への出し入れが多い列は、**前と後ろの相手**だけを持つ（双方向リスト）。
