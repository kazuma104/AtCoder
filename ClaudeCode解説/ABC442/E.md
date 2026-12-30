# ABC442 E - Laser Takahashi

[問題ページ](https://atcoder.jp/contests/abc442/tasks/abc442_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：角度を整数で正確に並べる**

## 問題の要約

原点のまわりに N 体のモンスターがいます。Q 回、「モンスター A の方向から、時計回りにモンスター B の方向まで回るとき、レーザーに当たるモンスターの数（A, B の方向も含む）」を答えてください。

- N, Q ≤ 2×10^5、座標は 10^9 以下

## 考え方

全部のモンスターを、時計回りの角度の順に並べ、同じ方向のものをまとめます。方向ごとの個数の**累積和**を作れば、A の方向から B の方向までの個数は、引き算で求まります。B の方が前にあるときは、1周をまたぐので、全体の個数を足します。

### 角度の正確な並べ替え

小数の角度は、座標が 10^9 と大きいので、とても近い2つの方向を区別できません。整数で並べます。

まず、4つの向き（象限）に分け、それぞれを 90 度ずつ回して「x > 0、y ≥ 0」の形にします。その中では、角度の大きさは `y ÷ x` の大きさと同じです。

2つの違う分数の差は、`1 ÷ 10^18` 以上あります。だから、`y × 2^62 ÷ x` の切り捨てを使えば、違う分数は違う整数に、同じ分数は同じ整数になります（2^62 は 4×10^18 より大きい）。

## 小さい例で確認

入力
```text
4 3
1 0
0 1
-2 0
0 2
1 2
2 1
1 4
```

出力
```text
4
3
4
```

時計回りに (1,0) → (−2,0) → (0,1) と (0,2) の順です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    keys = []
    for i in range(N):
        x, y = data[2 + 2 * i], -data[3 + 2 * i]  # 上下を逆にして、時計回りにする
        turn = 0
        while not (x > 0 and y >= 0):
            x, y = y, -x  # 90 度回す
            turn += 1
        keys.append((turn << 100) + (y << 62) // x)
    order = sorted(set(keys))
    index = {k: i for i, k in enumerate(order)}
    place = [index[k] for k in keys]
    total = [0] * (len(order) + 1)
    for p in place:
        total[p + 1] += 1
    for i in range(len(order)):
        total[i + 1] += total[i]
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 2 * Q, 2):
        a, b = place[data[q] - 1], place[data[q + 1] - 1]
        c = total[b + 1] - total[a]
        if a > b:
            c += N
        out.append(c)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N + Q)

## 間違えやすいところ

- A と B が同じ方向のときは回りません。その方向の個数だけを答えます。

## 覚えておきたいこと

角度の並べ替えは、**象限に分けて、分数を大きい整数に直す**と、正確で速い。
