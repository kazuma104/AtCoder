# ABC417 F - Random Gathering

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ値が続く区間をまとめて持つ**

## 問題の要約

N 枚の皿に石があります。「L〜R 番目の石を全部取り、L〜R のどれか1枚（同じ確率）に全部乗せる」操作を M 回行った後の、各皿の石の個数の期待値を求めてください（998244353 で割った余り）。

- N, M ≤ 2×10^5

## 考え方

期待値だけを考えると、1回の操作で、L〜R 番目の期待値は全部、「L〜R の期待値の合計 ÷ 個数」になります。つまり、「区間の合計を求め、区間を全部**同じ値**に変える」問題です。

### 区間ごとにまとめる

同じ値が続く部分を1つの区間として持ちます。操作では、

1. L の前と R の後ろで、区間を切る
2. L〜R に入る区間を全部見て、`値 × 長さ` を合計する
3. それらを消して、1つの区間にする

見た区間は消えるので、見る回数の合計は `N + 2M` 以下です。

### 区間を探す

区間の始まりの場所に 1 を書いた、長さ N の `bytearray` を使います。「L 以前の、一番近い始まり」は `rfind`、「次の始まり」は `find` で探せます。普通の Python（CPython）では、メモリを一気に調べるのでとても速いです。PyPy では遅くなることがあるので、この解答は **CPython** で提出してください。

## 小さい例で確認

入力
```text
5 2
30 5 8 9 48
1 4
3 5
```

出力
```text
13 13 665496260 665496260 665496260
```

1回目で 52 ÷ 4 = 13 ずつ、2回目で (13 + 13 + 48) ÷ 3 です。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    value = data[2:2 + N]  # value[l] = l から始まる区間の値
    start = bytearray([1]) * N + bytearray([1])  # 最後に番兵
    value.append(0)
    inverse = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inverse[i] = (MOD - MOD // i) * inverse[MOD % i] % MOD
    for i in range(2 + N, 2 + N + 2 * M, 2):
        l, r = data[i] - 1, data[i + 1]
        for x in (l, r):  # x で区間を切る
            if not start[x]:
                value[x] = value[start.rfind(1, 0, x)]
                start[x] = 1
        total = 0
        a = l
        while a < r:
            b = start.find(1, a + 1)
            total += value[a] * (b - a)
            start[a] = 0
            a = b
        start[l] = 1
        value[l] = total % MOD * inverse[r - l] % MOD
    ans = []
    for i in range(N):
        if start[i]:
            v = value[i]
        ans.append(v)
    print(*ans)


main()
```

計算量：区間を見る回数は O(N + M)

## 間違えやすいところ

- 期待値は足し算ができるので、確率の全部の場合を考えなくてよいです。

## 覚えておきたいこと

「区間を同じ値にする」操作だけなら、**同じ値の区間にまとめて持つ**。消した分だけ見るので速い。
