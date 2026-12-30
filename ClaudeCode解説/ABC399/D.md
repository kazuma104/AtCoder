# ABC399 D - Switch Seats

[問題ページ](https://atcoder.jp/contests/abc399/tasks/abc399_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ目同士、2つ目同士が隣にいる**

## 問題の要約

長さ 2N の列に、1〜N が2回ずつ並んでいます。「a 同士も b 同士も隣り合っていないが、a と b の入れかえだけで、どちらも隣り合うようにできる」という組 (a, b) は何個ありますか（テストケースは T 個、N の合計は 2×10^5 以下）。

## 考え方

a と b の入れかえでは、4人が座っている**4つの場所**は変わりません。だから、両方を隣り合わせにできるのは、4つの場所が、隣同士の2か所ずつの、2つの組に分けられるときです。

元の列では a 同士も b 同士も隣り合っていないので、どちらの組も「a と b が隣り合っている」形です。つまり、

- a の1つ目と b の1つ目が隣
- a の2つ目と b の2つ目が隣

列の隣同士 `(A_i, A_{i+1})` を全部見て、どちらも1つ目で、2つ目同士も隣なら数えます。1つ目同士が隣になるのは1か所だけなので、同じ組を2回数えることはありません。

## 小さい例で確認

入力
```text
1
4
1 2 3 4 1 2 4 3
```

出力
```text
2
```

(1, 2) と (3, 4) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        A = data[p + 1:p + 1 + 2 * N]
        p += 1 + 2 * N
        first = [-1] * (N + 1)
        second = [-1] * (N + 1)
        for i, a in enumerate(A):
            if first[a] < 0:
                first[a] = i
            else:
                second[a] = i
        ans = 0
        for i in range(2 * N - 1):
            a, b = A[i], A[i + 1]
            if first[a] == i and first[b] == i + 1 and abs(second[a] - second[b]) == 1:
                if second[a] - first[a] > 1 and second[b] - first[b] > 1:
                    ans += 1
        print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- 最初から a 同士が隣り合っている場合は、数えません。

## 覚えておきたいこと

「入れかえても、使う場所は同じ」。**場所の形**だけを考える。
