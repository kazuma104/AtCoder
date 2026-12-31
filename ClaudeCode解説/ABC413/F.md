# ABC413 F - No Passage

[問題ページ](https://atcoder.jp/contests/abc413/tasks/abc413_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2番目に近い隣が決まったら、そのマスも決まる**

## 問題の要約

H×W のマスの上のコマを、高橋くんがゴールへ動かします。毎回、青木くんが先に、使えない向きを1つ決めます。全部のマスについて、ゴールまでの回数（着けないときは 0）を合計してください。

- H, W ≤ 3000、K ≤ 3000

## 考え方

青木くんは、いつも一番よい向きを禁止します。だから、高橋くんが進めるのは、**2番目に近い隣**です。

```
dist[v] = （隣のマスの dist のうち、2番目に小さい値） + 1
```

ゴールから**幅優先探索**を始めます。ゴールに近い順にマスが決まっていくので、あるマスが、決まった隣から「2回目に見つかった」とき、その距離 + 1 が、そのマスの答えです。

- 1回目に見つかったとき：印を付けるだけ
- 2回目：距離が決まり、次の回で、ここからさらに隣へ広げる
- 3回目以後：何もしない

2回見つからないマスは、着けないので 0 です。

マスは 900万個あります。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3 2
1 2
2 1
```

出力
```text
2
```

(1,1) と (2,2) は、両隣がゴールなので 1 です。ほかのマスは、2回見つかることがないので 0 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, K = data[:3]
    w = W + 2
    # state: 0 = まだ、1 = 1 回見つかった、2 = 決まった（まわりの壁も 2 にする）
    state = bytearray((H + 2) * w)
    for i in range(H + 2):
        state[i * w] = state[i * w + w - 1] = 2
    for j in range(w):
        state[j] = state[(H + 1) * w + j] = 2
    now = []
    for r, c in zip(data[3::2], data[4::2]):
        state[r * w + c] = 2
        now.append(r * w + c)
    ans = 0
    d = 0
    while now:
        d += 1
        after = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w):
                s = state[u]
                if s == 1:
                    state[u] = 2
                    after.append(u)
                elif s == 0:
                    state[u] = 1
        ans += d * len(after)
        now = after
    print(ans)


main()
```

計算量：O(HW)

## 間違えやすいところ

- 同じ回数の中で2回見つかった場合も、決まってよいです。

## 覚えておきたいこと

「相手に一番よい手を止められる」最短経路は、**2回目に見つかったとき**に決まる幅優先探索。
