# ABC385 C - Illuminate Buildings

[問題ページ](https://atcoder.jp/contests/abc385/tasks/abc385_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間隔を決めて、続く個数を数える**

## 問題の要約

N 棟のビルから、高さが同じで、等間隔に並んでいるものを選びます。最大で何棟選べますか。

- N, H ≤ 3000

## 考え方

間隔 d を 1 から N − 1 まで全部試します。

間隔 d のとき、`run[i]` = 「i 番目で終わる、間隔 d で同じ高さが続く個数」とすると、

- `H[i] = H[i − d]` なら `run[i] = run[i − d] + 1`
- 違えば `run[i] = 1`

全部で `3000 × 3000 ÷ 2` = 450万回です。

**PyPy** だと余裕を持って間に合います。

## 小さい例で確認

入力
```text
8
5 7 5 7 7 5 7 7
```

出力
```text
3
```

高さ 7 の、2, 5, 8 番目が間隔 3 で並んでいます。

## コード

```python
def main():
    N = int(input())
    H = list(map(int, input().split()))
    best = 1
    for d in range(1, N):
        run = [1] * N
        for i in range(d, N):
            if H[i] == H[i - d]:
                run[i] = run[i - d] + 1
                if run[i] > best:
                    best = run[i]
    print(best)


main()
```

計算量：O(N²)

## 間違えやすいところ

- 1棟だけでもよいので、答えは必ず 1 以上です。

## 覚えておきたいこと

等間隔の問題は、**間隔を決めて**、1つ前（i − d）の結果を使う。
