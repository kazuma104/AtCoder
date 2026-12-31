# ABC207 D - Congruence Points

[問題ページ](https://atcoder.jp/contests/abc207/tasks/abc207_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重心を合わせて回転**

## 問題の要約

平面上の N 個の点の集合 S を、回転と平行移動だけで T に一致させられるか判定してください。

- N ≤ 100

## 考え方

### 平行移動をなくす

一致するなら、**重心**（座標の平均）も一致します。だから、どちらも重心が原点に来るように動かせば、あとは回転だけを考えればよいです。

割り算の小数を避けるため、全部を N 倍して `N × 座標 − 座標の合計` とします。

### 回転を決める

S の中の、原点でない点 s を1つ選びます。これが T のどの点 t に移るかを、N 通り全部試します。原点からの距離が同じでなければいけません。

### 複素数で回転

点 (x, y) を複素数 `x + yi` と考えると、s を t に移す回転は `t ÷ s` を掛けることです。S の点 p は `p × t ÷ s` に移ります。これが T の集合と一致するかを調べますが、割り算を避けるため、両辺に s を掛けて

```
{p × t} と {q × s}（q は T の点）が同じ集合か
```

を、整数のまま調べます。

## 小さい例で確認

入力
```text
2
0 0
0 1
5 5
7 5
```

出力
```text
No
```

2点の距離が 1 と 2 で違います。

## コード

```python
N = int(input())


def read():
    points = [tuple(map(int, input().split())) for _ in range(N)]
    sx = sum(x for x, y in points)
    sy = sum(y for x, y in points)
    return [(N * x - sx, N * y - sy) for x, y in points]  # 重心を原点に


def times(p, q):
    # 複素数の掛け算
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


S = read()
T = read()
if N == 1:
    print("Yes")
else:
    s = S[0] if S[0] != (0, 0) else S[1]
    target = {times(q, s) for q in T}
    answer = "No"
    for t in T:
        if t[0]**2 + t[1]**2 == s[0]**2 + s[1]**2:
            if {times(p, t) for p in S} == target:
                answer = "Yes"
                break
    print(answer)
```

計算量：O(N²)

## 間違えやすいところ

- 小数の角度で計算すると、誤差で「同じ点」の判定を間違えることがあります。

## 覚えておきたいこと

平行移動は**重心をそろえて**なくし、回転は**1点の行き先を全部試す**。
