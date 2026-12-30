# ABC206 F - Interval Game 2

[問題ページ](https://atcoder.jp/contests/abc206/tasks/abc206_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間を選ぶと左右に分かれる**

## 問題の要約

N 個の区間から、交互に1つずつ選びます。すでに選ばれた区間と重なるものは選べません。選べなくなった方が負けです。どちらが勝ちますか。

- N, 座標 ≤ 100、T ≤ 20

## 考え方

### Grundy 数

使える範囲を [l, r) とします。その中の区間 [L, R) を選ぶと、残りは **[l, L) と [R, r)** の、関係のない2つのゲームに分かれます。

このようなゲームは **Grundy 数**で解きます。

- 分かれたゲームの Grundy 数は、2つの XOR
- `g(l, r)` = 選べる手の結果に**含まれない、最小の 0 以上の整数**（mex）
- 全体の Grundy 数が 0 でなければ先手（Alice）の勝ち

範囲は最大で約5000通り、それぞれ100個の区間を調べます。短い範囲から順に計算します。

回数が多いので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
1
2
1 3
3 5
```

出力
```text
Bob
```

2つとも選べるので、2回目を選んだ Bob の勝ちです。

## コード

```python
for _ in range(int(input())):
    N = int(input())
    segments = [tuple(map(int, input().split())) for _ in range(N)]
    g = [[0] * 101 for _ in range(101)]
    for l in range(99, 0, -1):
        inside = [(a, b) for a, b in segments if a >= l]
        for r in range(l + 1, 101):
            results = {g[l][a] ^ g[b][r] for a, b in inside if b <= r}
            value = 0
            while value in results:
                value += 1
            g[l][r] = value
    print("Alice" if g[1][100] else "Bob")
```

計算量：1つにつき O(座標² × N)

## 間違えやすいところ

- 端だけが触れている区間（[1,3) と [3,5)）は重なりません。

## 覚えておきたいこと

手を打つと分かれるゲームは、**Grundy 数の XOR**。
