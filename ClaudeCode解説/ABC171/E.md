# ABC171 E - Red Scarf

[問題ページ](https://atcoder.jp/contests/abc171/tasks/abc171_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：XORの打ち消し**

## 問題の要約

N 匹（偶数）のすぬけくんが、それぞれ「自分以外の全部の数の XOR」を計算した値 a_i が分かっています。もとの数を求めてください。

- N ≤ 2×10^5

## 考え方

もとの数を x_i、全部の XOR を X とすると、`a_i = X xor x_i` です。

全部の a を XOR すると、X が N 回出てきます。N は偶数なので X は消え、`x_1 xor x_2 xor ... = X` が残ります。つまり、**a の全部の XOR が X** です。

X が分かれば、`x_i = a_i xor X` です。

## 小さい例で確認

入力
```text
4
20 11 9 24
```

出力
```text
26 5 7 22
```

全部の XOR は 14。20 xor 14 = 26 です。

## コード

```python
N = int(input())
a = list(map(int, input().split()))
X = 0
for v in a:
    X ^= v
print(*[v ^ X for v in a])
```

計算量：O(N)

## 間違えやすいところ

- N が奇数だと X が消えてしまい、この方法は使えません。

## 覚えておきたいこと

同じ数を **2回 XOR すると消える**。
