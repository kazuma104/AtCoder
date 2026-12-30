# ABC291 D - Flip Cards

[問題ページ](https://atcoder.jp/contests/abc291/tasks/abc291_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直前のカードの向きだけを覚える**

## 問題の要約

N 枚のカードが並び、表に A_i、裏に B_i が書かれています。何枚か裏返して、隣同士の見えている数が全部違うようにする方法は何通りですか（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

次のカードを置けるかどうかは、**直前のカードの見えている数**だけで決まります。

- `front` = i 番目のカードを表にして、条件を満たす方法の数
- `back` = 裏にして、条件を満たす方法の数

次のカードを表にするとき、

- 直前が表で、`A_{i} ≠ A_{i+1}` なら front を足す
- 直前が裏で、`B_{i} ≠ A_{i+1}` なら back を足す

裏にするときも同じように計算します。

## 小さい例で確認

入力
```text
3
1 2
4 2
3 4
```

出力
```text
4
```

(1,4,3), (1,2,3), (1,2,4), (2,4,3) です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
MOD = 998244353
a, b = map(int, input().split())
front = back = 1
for _ in range(N - 1):
    c, d = map(int, input().split())
    new_front = (front if a != c else 0) + (back if b != c else 0)
    new_back = (front if a != d else 0) + (back if b != d else 0)
    front, back = new_front % MOD, new_back % MOD
    a, b = c, d
print((front + back) % MOD)
```

計算量：O(N)

## 間違えやすいところ

- 表と裏に同じ数が書かれていても、裏返す・返さないは別の方法として数えます。

## 覚えておきたいこと

「隣同士」の条件は、**直前の状態だけ**を持つ DP。
