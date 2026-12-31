# ABC065 C - Reconciled?

[問題ページ](https://atcoder.jp/contests/abc065/tasks/arc076_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順列と場合分け**

## 問題の要約

犬 N 匹と猿 M 匹を1列に並べます。犬同士、猿同士が隣り合わない並べ方は何通りありますか。10^9+7 で割った余りを求めてください。

## 考え方

隣り合わないようにするには、犬と猿を交互に並べるしかありません。匹数の差で場合分けします。

- **差が2以上** → 不可能なので 0
- **差が1** → 多い方が両端に来るので、並びの形は1通り。`N! × M!`
- **同じ数** → 「犬から始まる」と「猿から始まる」の2通り。`2 × N! × M!`

犬も猿もそれぞれ区別するので、犬の並び順 N! と猿の並び順 M! を掛けます。

## 小さい例で確認

入力
```text
2 1
```

出力
```text
2
```

犬・猿・犬の形だけで、犬の入れ替えが2通りです。

## コード

```python
N, M = map(int, input().split())
MOD = 10**9 + 7


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i % MOD
    return result


if abs(N - M) >= 2:
    print(0)
else:
    ans = factorial(N) * factorial(M) % MOD
    if N == M:
        ans = ans * 2 % MOD
    print(ans)
```

計算量：O(N + M)

## 間違えやすいところ

- `math.factorial` で大きな数をそのまま作ると遅くなります。途中で余りを取ります。

## 覚えておきたいこと

**並びの形**を先に決め、それぞれの順番を掛ける。
