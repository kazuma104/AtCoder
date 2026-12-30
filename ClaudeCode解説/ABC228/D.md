# ABC228 D - Linear Probing

[問題ページ](https://atcoder.jp/contests/abc228/tasks/abc228_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次の空きをUnion-Findで**

## 問題の要約

長さ 2^20 の輪になった列に、数 x を入れます。場所は x を 2^20 で割った余りで、もう埋まっていれば、次の空いている場所に入れます。質問には、その場所の値を答えてください。

- Q ≤ 2×10^5

## 考え方

同じ場所に何度も入れようとすると、1つずつ探すのは遅すぎます。

`next[i]` = 「i 以降で、空いている場所の候補」を覚えておきます。

- 空いているとき：`next[i] = i`
- 埋まったとき：`next[i] = i + 1`

空きを探すには、`next` を変わらなくなるまでたどります。たどった場所の `next` を、先へ短くつなぎ変えておけば（**経路圧縮**）、次からは速くなります。これは Union-Find と同じ考え方です。

## 小さい例で確認

入力
```text
4
1 5
1 1048581
2 6
2 7
```

出力
```text
1048581
-1
```

1048581 も余りは 5 ですが、埋まっているので 6 に入ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = 1 << 20
    A = [-1] * N
    next_ = list(range(N))
    out = []
    for i in range(1, len(data), 2):
        t, x = data[i], data[i + 1]
        h = x % N
        if t == 1:
            while next_[h] != h:
                next_[h] = next_[next_[h]]  # 短くつなぎ変える
                h = next_[h]
            A[h] = x
            next_[h] = (h + 1) % N
        else:
            out.append(A[h])
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- 最後の場所の次は、先頭の 0 です。

## 覚えておきたいこと

「次の空き」を何度も探すなら、**Union-Find のようにまとめて飛ばす**。
