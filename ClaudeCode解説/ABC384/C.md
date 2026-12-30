# ABC384 C - Perfect Standings

[問題ページ](https://atcoder.jp/contests/abc384/tasks/abc384_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：31 通りの名前を作って並べ替える**

## 問題の要約

5問の配点が a ≤ b ≤ c ≤ d ≤ e です。`ABCDE` から1文字以上を順番どおりに選んだ 31 通りの名前の人が、その名前の問題だけを解きました。点数の高い順（同じなら名前の辞書順）に、名前を出力してください。

## 考え方

1文字以上の選び方は、`2^5 − 1 = 31` 通りです。5ビットの整数で、「どの文字を選ぶか」を表します。

それぞれについて、点数と名前を作り、`(−点数, 名前)` の組で並べ替えます。点数をマイナスにすると、「点数は大きい順、名前は小さい順」が一度にできます。

## 小さい例で確認

入力
```text
400 500 600 700 800
```

出力
```text
ABCDE
BCDE
ACDE
ABDE
ABCE
ABCD
CDE
BDE
ADE
BCE
ACE
BCD
ABE
ACD
ABD
ABC
DE
CE
BE
CD
AE
BD
AD
BC
AC
AB
E
D
C
B
A
```

公式の例と同じです。

## コード

```python
points = list(map(int, input().split()))
people = []
for bits in range(1, 32):
    chosen = [i for i in range(5) if bits >> i & 1]
    score = sum(points[i] for i in chosen)
    name = "".join("ABCDE"[i] for i in chosen)
    people.append((-score, name))
people.sort()
for _, name in people:
    print(name)
```

計算量：O(1)

## 間違えやすいところ

- 同じ点数の人の順番（辞書順）に気をつけます。

## 覚えておきたいこと

「選ぶ・選ばない」の全部の組は、**ビット**で作る。並べ替えの向きは、マイナスで変える。
