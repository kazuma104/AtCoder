# ABC023 D - 射撃王

[問題ページ](https://atcoder.jp/contests/abc023/tasks/abc023_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索 + 貪欲法**

## 問題の要約

N 個の風船があり、風船 i は最初の高さ H、1秒ごとに S 上がります。0秒目から1秒に1個ずつ割ります。割ったときの高さの**最大値**を、できるだけ小さくしてください。

- N ≤ 10^5

## 考え方

### 答えを決め打つ

「すべての風船を、高さ X 以下で割れるか？」を考えます。X が大きいほど簡単になるので、**二分探索**で最小の X を探せます。

### 判定の方法

X を決めると、風船ごとに**締め切り**が決まります。

```
締め切り = (X − H) ÷ S （切り捨て）
```

締め切りが早い順に割るのが最適です。並べ替えて、i 番目（0始まり）の締め切りが i 以上なら、全部間に合います。

### 答えの範囲

- 下限：一番高い風船の最初の高さ（これより小さくはできない）
- 上限：最後の時刻まで待ったときの高さの最大

## 小さい例で確認

入力
```text
3
5 6
12 4
14 7
```

出力
```text
17
```

X = 17 なら、締め切りは (17−5)÷6 = 2、(17−12)÷4 = 1、(17−14)÷7 = 0 です。並べると 0, 1, 2 で、ちょうど間に合います。X = 16 だと 1, 1, 0 になり、2秒目に割れる風船がないので間に合いません。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
balloons = [tuple(map(int, input().split())) for _ in range(N)]


def possible(X):
    # 全部を高さ X 以下で割れるか
    limits = sorted((X - h) // s for h, s in balloons)
    return all(limit >= i for i, limit in enumerate(limits))


ng = max(h for h, s in balloons) - 1
ok = max(h + s * (N - 1) for h, s in balloons)
while ok - ng > 1:
    mid = (ok + ng) // 2
    if possible(mid):
        ok = mid
    else:
        ng = mid
print(ok)
```

計算量：O(N log N × log(答えの範囲))

## 間違えやすいところ

- 「高い順」や「速い順」に割るだけでは最適になりません。高さと速さの両方が関係するからです。
- 締め切りの割り算は切り捨てです。

## 覚えておきたいこと

「**最大値の最小化**」は二分探索。締め切りがある仕事は、早い順に片付ける。
