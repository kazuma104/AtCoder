# ABC303 F - Damage over Time

[問題ページ](https://atcoder.jp/contests/abc303/tasks/abc303_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りのターン数で、最善の呪文が決まる**

## 問題の要約

体力 H のモンスターに、毎ターン1つの呪文を使います。呪文 j は、使ったターンから t_j ターンの間、毎ターン d_j の体力を減らします。体力を 0 以下にできる最小のターン数を求めてください。

- N ≤ 3×10^5、H ≤ 10^18

## 考え方

X ターンで倒すとします。残りが k ターンのときに使った呪文 j は、最後までに `d_j × min(t_j, k)` 減らします。だから、残り k ターンのときの最善は、

```
best(k) = max_j d_j × min(t_j, k)
```

で、合計は `best(1) + best(2) + … + best(X)` です。これが H 以上になる最小の X を求めます。best(k) は X に関係しないので、k = 1 から順に足していけばよいです。

### 区間にまとめる

k は大きくなるので、t_j の値で区切って考えます。t を小さい順に並べ、`前の t < k ≤ 次の t` の範囲では、

- `t_j < k` の呪文の最大：`P = max(t_j × d_j)`（k に関係しない）
- `t_j ≥ k` の呪文の最大：`k × D`（D は、残りの呪文の d の最大）

だから、`best(k) = max(P, k × D)` です。k が小さい間は P、大きくなると k × D です。

- P の部分：割り算で、何ターン必要か分かる
- k × D の部分：等差数列の和なので、二分探索で分かる

## 小さい例で確認

入力
```text
2 20
2 2
5 1
```

出力
```text
6
```

best は 2, 4, 4, 4, 5, 5, … で、合計が 6ターン目に 24 になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, H = data[0], data[1]
    spells = sorted(zip(data[2::2], data[3::2]))
    largest = [0] * (N + 1)  # i 番目以後の d の最大
    for i in range(N - 1, -1, -1):
        largest[i] = max(largest[i + 1], spells[i][1])
    P = 0
    done = 0  # 今まで考えた k
    for i in range(N):
        t, d = spells[i]
        D = largest[i]
        if t > done:
            # best(k) = P の部分（k * D <= P）
            end = min(t, P // D)
            if end > done:
                need = (H + P - 1) // P
                if need <= end - done:
                    print(done + need)
                    return
                H -= P * (end - done)
                done = end
            # best(k) = k * D の部分
            if t > done:
                total = D * (t * (t + 1) - done * (done + 1)) // 2
                if total >= H:
                    low, high = done, t
                    while high - low > 1:
                        mid = (low + high) // 2
                        if D * (mid * (mid + 1) - done * (done + 1)) // 2 >= H:
                            high = mid
                        else:
                            low = mid
                    print(high)
                    return
                H -= total
                done = t
        P = max(P, t * d)
    print(done + (H + P - 1) // P)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 一番大きい t をこえると、ずっと best(k) = P のままです。

## 覚えておきたいこと

「残り時間」で考えると、**毎ターンの最善が、ほかのターンと関係なく決まる**。
