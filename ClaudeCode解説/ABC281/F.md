# ABC281 F - Xor Minimization

[問題ページ](https://atcoder.jp/contests/abc281/tasks/abc281_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上のビットから順に、2つに分ける**

## 問題の要約

数列 a の全部の数に、同じ数 x を XOR します。その後の最大値の、最小値を求めてください。

- N ≤ 1.5×10^5、a_i < 2^30

## 考え方

上のビットから順に考えます。あるビットについて、

- 全部の数で同じ（全部 0 か、全部 1）なら、x をうまく選んで、このビットを全部 0 にできる
- 0 の数と 1 の数が両方あるなら、x をどう選んでも、**どちらかのグループ**のこのビットは 1 になる

両方あるときは、1 になったグループが最大値になるので、もう片方のグループは忘れてよいです。どちらを 1 にするかを選べるので、

```
f(数のグループ, ビット) = 2^ビット + min(f(0 のグループ), f(1 のグループ))
```

です。ビットを1つずつ下げながら、数のグループを2つに分けていきます。1つのビットで見る数は全部で N 個なので、`30 × N` 回で済みます。

## 小さい例で確認

入力
```text
3
4 6 7
```

出力
```text
2
```

x = 6 なら 2, 0, 1 です。

## コード

```python
def solve(group, bit):
    if bit < 0:
        return 0
    zero = [a for a in group if a >> bit & 1 == 0]
    one = [a for a in group if a >> bit & 1]
    if not zero or not one:
        return solve(group, bit - 1)
    return (1 << bit) + min(solve(zero, bit - 1), solve(one, bit - 1))


N = int(input())
A = list(set(map(int, input().split())))  # 同じ数は 1 つでよい
print(solve(A, 29))
```

計算量：O(30 N)

## 間違えやすいところ

- 再帰の深さは30までなので、問題ありません。

## 覚えておきたいこと

XOR と最大値は、**上のビットから順に決めて**、数を2つに分けていく。
