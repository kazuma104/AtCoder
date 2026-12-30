# ABC376 F - Hands on Ring (Hard)

[問題ページ](https://atcoder.jp/contests/abc376/tasks/abc376_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：指示された手の場所は決まるので、もう一方だけ覚える**

## 問題の要約

輪の形の N 個のパーツの、1 を左手、2 を右手で持っています。1回の操作で、片方の手を隣に動かせます（もう一方の手がある所には行けない）。「左（右）手が T_i を持つ」という Q 個の指示に順に従う、最小の操作回数を求めてください。

- N, Q ≤ 3000

## 考え方

指示を終えた直後、指示された手は T_i にいます。だから、状態は**もう一方の手の場所**だけです。

### 1回の動き

手を cur から T へ動かす方法は、右回りと左回りの2通りです。もう一方の手が道の途中にいたら、T の**1つ先**まで押していきます。

右回りで考えると、`d = T までの距離`、`e = もう一方の手までの距離` として、

- e > d：じゃまにならない。d 回
- e ≤ d：もう一方の手を T の1つ先まで動かす。`d + (d + 1 − e)` 回

もう一方の手は、必要になるまで動かさなくてよいので、この動きだけで十分です。

### 状態の数

もう一方の手の場所は、最初の場所か、今までの指示の場所の近くだけです。`{もう一方の手の場所: 最小の回数}` を辞書で持ちます。状態は 1回で多くても N 個なので、全部で 3000 × 3000 × 2 回です。

次の指示が同じ手なら、cur は1つに決まっていて、もう一方が状態の数だけあります。違う手なら、逆になります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
6 3
R 4
L 5
R 5
```

出力
```text
6
```

右手が 2 → 4（2回）、左手が 1 → 6 → 5（2回）、次は左手を 6 によけて右手が 5 へ（2回）です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    fixed = 0  # 前の指示で動かした手の場所
    who = "L"
    INF = 1 << 60
    state = {1: 0}  # もう一方の手の場所 -> 最小の回数
    for _ in range(Q):
        h, t = input().split()
        t = int(t) - 1
        new = {}
        for place, cost in state.items():
            if h == who:
                cur, other = fixed, place
            else:
                cur, other = place, fixed
            for sign in (1, -1):  # 右回りと左回り
                d = (t - cur) * sign % N
                e = (other - cur) * sign % N
                if e > d:
                    after, c = other, cost + d
                else:
                    after, c = (t + sign) % N, cost + 2 * d + 1 - e
                if c < new.get(after, INF):
                    new[after] = c
        state = new
        who, fixed = h, t
    print(min(state.values()))


main()
```

計算量：O(NQ)

## 間違えやすいところ

- 毎回、短い方に回るのが最善とは限りません。後の指示に影響します。

## 覚えておきたいこと

2つのものを動かす DP は、**片方の場所が決まっている時点**を見れば、状態が1つ減る。
