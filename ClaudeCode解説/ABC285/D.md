# ABC285 D - Change Usernames

[問題ページ](https://atcoder.jp/contests/abc285/tasks/abc285_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：名前の変更に輪があるか**

## 問題の要約

N 人のユーザーが、名前を S_i から T_i に変えたがっています。1人ずつ変更し、そのとき使われている名前には変えられません。全員が変更できる順番があるか判定してください。

- N ≤ 10^5、S は全部違い、T も全部違う

## 考え方

ユーザー i の希望する名前 T_i を、今ほかの人 j が使っているなら、**j が先に**変更しなければなりません。

名前を頂点、変更を `S_i → T_i` の矢印とします。

- 矢印が一本道なら、最後の人から順に変更できる
- 矢印が**輪**になっていると、全員が誰かを待つことになり、誰も始められない

だから、輪があるかどうかを調べればよいです。S も T も全部違うので、1つの頂点から出る矢印も、入る矢印も1本までです。

**UnionFind** で、矢印の両端を順につないでいき、「すでにつながっている2つ」をつなごうとしたら、輪があります。

## 小さい例で確認

入力
```text
3
a b
b c
c a
```

出力
```text
No
```

3人がおたがいを待っています。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
parent = {}


def find(x):
    parent.setdefault(x, x)
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


ok = True
for _ in range(N):
    s, t = input().split()
    a, b = find(s), find(t)
    if a == b:
        ok = False
    parent[a] = b
print("Yes" if ok else "No")
```

計算量：O(N log N)

## 間違えやすいところ

- 誰も使っていない名前になら、いつでも変えられます。

## 覚えておきたいこと

「順番に待つ」関係に**輪があるとできない**。
