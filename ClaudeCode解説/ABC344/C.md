# ABC344 C - A+B+C

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：作れる合計を全部、集合に入れておく**

## 問題の要約

3つの数列 A, B, C から1つずつ選んで、和を X にできるかを、Q 回答えてください。

- 数列の長さ ≤ 100、Q ≤ 2×10^5

## 考え方

3つの選び方は `100³` = 100万通りです。先に**全部の和を作って、集合**に入れておけば、1回の質問は O(1) で答えられます。

質問のたびに調べ直すと、間に合いません。

## 小さい例で確認

入力
```text
3
1 2 3
2
2 4
6
1 2 4 8 16 32
4
1 5 10 50
```

出力
```text
No
Yes
Yes
No
```

5 = 1 + 2 + 2 です。

## コード

```python
input()
A = list(map(int, input().split()))
input()
B = list(map(int, input().split()))
input()
C = list(map(int, input().split()))
input()
X = list(map(int, input().split()))
AB = {a + b for a in A for b in B}
sums = {x + c for x in AB for c in C}
print("\n".join("Yes" if x in sums else "No" for x in X))
```

計算量：O(N M L + Q)

## 間違えやすいところ

- リストのまま `in` を使うと、1回に 100 万回の比べ方が必要になります。集合を使います。

## 覚えておきたいこと

質問が多いときは、**答えを先に全部作っておく**。
