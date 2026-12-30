# ABC453 E - Team Division

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：チームの人数を決めて、だれがどちらに入れるかを数える**

## 問題の要約

N 人を、チーム A と B に分けます（どちらも 1 人以上）。選手 i のチームの人数は、L_i 以上 R_i 以下でなければなりません。分け方の個数を、998244353 で割った余りで求めてください。

- N ≤ 2×10^5

## 考え方

チーム A の人数を a と決めます。B は N − a 人です。選手 i は、

- `L_i ≤ a ≤ R_i` なら、A に入れる
- `L_i ≤ N − a ≤ R_i` なら、B に入れる

### 数える

a ごとに、

- `x` = A に入れる人数
- `y` = B に入れる人数（x の表の、N − a の所と同じ）
- `z` = どちらにも入れる人数

とします。どちらにも入れない人がいる（`x + y − z < N`）なら、0 通りです。

A にしか入れない人は `x − z` 人なので、A の残り `a − (x − z)` 人を、どちらにも入れる z 人から選びます。`C(z, a − (x − z))` 通りです。

x と z は、a の範囲に 1 を足す操作なので、**差分の配列（いもす法）**で求めます。どちらにも入れる a の範囲は、`max(L, N − R) 〜 min(R, N − L)` です。

## 小さい例で確認

入力
```text
4
1 3
2 2
1 2
2 3
```

出力
```text
6
```

A が 2 人の C(4, 2) = 6 通りです（2 番目の人が 2 人チームに必要）。

## コード

```python
def main():
    MOD = 998244353
    N = int(input())
    x = [0] * (N + 2)
    z = [0] * (N + 2)
    for _ in range(N):
        l, r = map(int, input().split())
        x[l] += 1
        x[r + 1] -= 1
        s, t = max(l, N - r), min(r, N - l)
        if s <= t:
            z[s] += 1
            z[t + 1] -= 1
    for a in range(1, N + 1):
        x[a] += x[a - 1]
        z[a] += z[a - 1]
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    ans = 0
    for a in range(1, N):
        both = z[a]
        k = a - (x[a] - both)
        if x[a] + x[N - a] - both == N and 0 <= k <= both:
            ans += fact[both] * inv[k] % MOD * inv[both - k]
    print(ans % MOD)


main()
```

計算量：O(N)

## 間違えやすいところ

- A と B は区別するので、入れかえた分け方も別に数えます。

## 覚えておきたいこと

人数の条件は、**人数を先に決めて**、「必ずこっち」「どちらでも」の人数を数える。
