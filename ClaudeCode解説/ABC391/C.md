# ABC391 C - Pigeonhole Query

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1羽から2羽、2羽から1羽になる時だけ数を変える**

## 問題の要約

鳩 1〜N が、巣 1〜N に1羽ずついます。「鳩 P を巣 H へ移す」「2羽以上いる巣の個数を答える」を Q 回行ってください。

- N ≤ 10^6、Q ≤ 3×10^5

## 考え方

覚えておくのは次の3つです。

- `nest[p]` = 鳩 p がいる巣
- `count[h]` = 巣 h にいる鳩の数
- `many` = 2羽以上いる巣の個数

鳩が動くと、鳩の数が変わる巣は2つだけです。

- 出ていく巣が 2羽 → 1羽 になるなら、many を1減らす
- 入る巣が 1羽 → 2羽 になるなら、many を1増やす

## 小さい例で確認

入力
```text
4 7
2
1 1 2
2
1 3 2
2
1 4 1
2
```

出力
```text
0
1
1
1
```

巣 2 に 1, 2, 3 が集まります。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
nest = list(range(N + 1))
count = [1] * (N + 1)
many = 0
for _ in range(Q):
    q = input().split()
    if q[0] == "2":
        print(many)
    else:
        p, h = int(q[1]), int(q[2])
        old = nest[p]
        if count[old] == 2:
            many -= 1
        count[old] -= 1
        if count[h] == 1:
            many += 1
        count[h] += 1
        nest[p] = h
```

計算量：O(N + Q)

## 間違えやすいところ

- 3羽 → 2羽 のときは、many は変わりません。

## 覚えておきたいこと

条件を満たす個数は、**変わる瞬間だけ**足し引きする。
