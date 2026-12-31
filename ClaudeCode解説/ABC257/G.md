# ABC257 G - Prefix Concatenation

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Zアルゴリズムと、届く範囲のジャンプ**

## 問題の要約

文字列 T を、S の先頭部分（接頭辞）をいくつかつなげて作ります。最小で何個必要ですか（作れなければ −1）。

- 長さ ≤ 5×10^5

## 考え方

### それぞれの場所から、何文字進めるか

T の i 文字目から始まる部分が、S の先頭と何文字一致するかを `z[i]` とします。すると、i からは `1〜z[i]` 文字のどれでも進めます。

z は、`S + "#" + T` に **Z アルゴリズム**を使うと、O(|S| + |T|) で全部求まります。Z アルゴリズムは、「前に調べた一致」を使って、同じくらべ方を繰り返さない方法です。

### 最小の回数

1回で「i から i + z[i] までのどこへでも」進めるので、k 回で行ける範囲は、いつも先頭からの**続いた範囲**です。今の範囲の中から次に行ける一番遠い所を求め、範囲を広げることを繰り返します。広がらなくなったら −1 です。

## 小さい例で確認

入力
```text
aba
ababaab
```

出力
```text
3
```

ab + aba + ab などで 3 個です。

## コード

```python
def main():
    S = input()
    T = input()
    A = S + "#" + T
    n = len(A)
    z = [0] * n
    l = r = 0  # A[l:r] が先頭と一致している
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        k = z[i]
        while i + k < n and A[k] == A[i + k]:
            k += 1
        z[i] = k
        if i + k > r:
            l, r = i, i + k

    z = z[len(S) + 1:]
    count = 0
    now = 0  # count 回で行ける一番遠い所
    far = 0  # あと 1 回で行ける一番遠い所
    for i in range(len(T)):
        if i + z[i] > far:
            far = i + z[i]
        if i == now:  # もう 1 回必要
            if far == i:
                print(-1)
                return
            count += 1
            now = far
            if now >= len(T):
                break
    print(count)


main()
```

計算量：O(|S| + |T|)

## 間違えやすいところ

- 間に "#" のような、文字列に出てこない文字をはさまないと、一致が S より長くなってしまいます。

## 覚えておきたいこと

「先頭と何文字一致するか」は **Z アルゴリズム**。範囲のジャンプの最小回数は、届く範囲を広げていく。
