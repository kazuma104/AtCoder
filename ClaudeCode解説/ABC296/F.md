# ABC296 F - Simultaneous Swap

[問題ページ](https://atcoder.jp/contests/abc296/tasks/abc296_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入れかえの回数の偶奇は変えられない**

## 問題の要約

長さ N の数列 A と B があります。違う3つの場所 i, j, k を選び、「A の i と j」「B の i と k」を同時に入れかえる操作を何回でもできます。A と B を同じにできるか判定してください。

- N ≥ 3

## 考え方

まず、A と B に入っている数の種類と個数が違えば、絶対に同じにはなりません。同じときを考えます。

### 同じ数が2つあるとき

いつでもできます。同じ数同士の入れかえは「何も変わらない入れかえ」として使えるので、片方の列だけを自由に動かせるからです。

### 全部違う数のとき

1回の操作で、A も B も「2つの入れかえ」をちょうど1回ずつ行います。

順列を並べ替えるのに必要な入れかえの回数の**偶奇**は決まっています。A と B は同時に1回ずつ増えるので、「A の偶奇と B の偶奇が同じかどうか」は変わりません。最後に A = B になるなら、最初も**偶奇が同じ**でなければなりません。

逆に、偶奇が同じなら、必ずできます。

### 偶奇の求め方

順列を輪に分けると、入れかえの回数は `N − 輪の個数` です。

## 小さい例で確認

入力
```text
3
1 2 3
2 1 3
```

出力
```text
No
```

A は0回、B は1回の入れかえで並ぶので、偶奇が違います。

## コード

```python
def parity(P):  # 並べ替えに必要な入れかえの回数の偶奇
    place = {x: i for i, x in enumerate(sorted(P))}
    seen = [False] * len(P)
    swaps = len(P)
    for s in range(len(P)):
        if not seen[s]:
            swaps -= 1
            while not seen[s]:
                seen[s] = True
                s = place[P[s]]
    return swaps % 2


N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
if sorted(A) != sorted(B):
    print("No")
elif len(set(A)) < N:
    print("Yes")
else:
    print("Yes" if parity(A) == parity(B) else "No")
```

計算量：O(N log N)

## 間違えやすいところ

- 「中身が同じなら Yes」だけでは、偶奇が違う場合に間違えます。

## 覚えておきたいこと

入れかえの問題では、**入れかえの回数の偶奇**が変わらないことに注目する。
