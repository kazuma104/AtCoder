# ABC082 C - Good Sequence

[問題ページ](https://atcoder.jp/contests/abc082/tasks/arc087_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数を数える**

## 問題の要約

数列からいくつか取り除き、「値 x はちょうど x 個ある」状態にします。取り除く個数の最小値を求めてください。

- N ≤ 10^5

## 考え方

値ごとに別々に考えられます。値 x が c 個あるとき、

- c ≥ x → x 個だけ残して、`c − x` 個取り除く
- c < x → 足りないので、`c` 個全部取り除く

これを全部の値について足します。

## 小さい例で確認

入力
```text
6
1 1 3 3 2 2
```

出力
```text
3
```

1 は2個なので1個除く、2 は2個でちょうどよい、3 は2個で足りないので2個除く。合計3個です。

## コード

```python
from collections import Counter

N = int(input())
count = Counter(map(int, input().split()))

ans = 0
for x, c in count.items():
    ans += c - x if c >= x else c
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 値は 10^9 までありますが、`Counter` なら出てきた値だけを扱えます。

## 覚えておきたいこと

値ごとに独立しているなら、**値ごとの個数**を数えて足す。
