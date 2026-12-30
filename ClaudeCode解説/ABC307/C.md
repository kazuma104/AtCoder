# ABC307 C - Ideal Sheet

[問題ページ](https://atcoder.jp/contests/abc307/tasks/abc307_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2枚のシートをずらして全部試す**

## 問題の要約

黒いマスのあるシート A と B を、好きな場所に（回転なしで）重ねて貼り、黒いマスを全部使って、シート X とぴったり同じ形にできるか判定してください。

- 縦横はどれも 10 以下

## 考え方

透明なマスは関係ないので、A, B, X を「**黒いマスの座標の集合**」で表します。

A をずらす量は、縦も横も −9〜9 で十分です。ずらした A が X の中に全部入る（X の部分集合になる）ものだけを集めます。B も同じようにします。

集めた A と B の全部の組について、合わせた集合が X と同じになるものがあれば Yes です。

## 小さい例で確認

入力
```text
3 5
#.#..
.....
.#...
2 2
#.
.#
5 3
...
#.#
.#.
.#.
...
```

出力
```text
Yes
```

公式の例と同じように、2枚を重ねて X を作れます。

## コード

```python
def read():
    H, W = map(int, input().split())
    rows = [input() for _ in range(H)]
    return {(i, j) for i in range(H) for j in range(W) if rows[i][j] == "#"}


A, B, X = read(), read(), read()


def placements(P):  # X の中に入るずらし方
    result = []
    for di in range(-9, 10):
        for dj in range(-9, 10):
            Q = {(i + di, j + dj) for i, j in P}
            if Q <= X:
                result.append(Q)
    return result


PA, PB = placements(A), placements(B)
print("Yes" if any(a | b == X for a in PA for b in PB) else "No")
```

計算量：O(ずらし方の数² × マスの数)

## 間違えやすいところ

- 黒いマスがはみ出してはいけません。X の外に出る置き方は使えません。

## 覚えておきたいこと

図形をずらす問題は、**座標の集合**にすると、部分集合や和集合の計算だけで済む。
