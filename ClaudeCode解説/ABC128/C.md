# ABC128 C - Switches

[問題ページ](https://atcoder.jp/contests/abc128/tasks/abc128_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bit全探索**

## 問題の要約

N 個のスイッチと M 個の電球があります。電球は、つながったスイッチのうち on の個数の偶奇が p_i と同じとき点灯します。全部点灯するスイッチの状態は何通りありますか。

- N, M ≤ 10

## 考え方

スイッチの状態は 2^10 = 1024 通りなので、全部試します。

状態を2進数で表します。電球につながるスイッチも2進数で表しておくと、`状態 & 電球` の1の個数が、on になっているスイッチの数です。

## 小さい例で確認

入力
```text
2 1
2 1 2
1
```

出力
```text
2
```

2つのうち、ちょうど1つが on のときで、2通りです。

## コード

```python
N, M = map(int, input().split())
bulbs = []
for _ in range(M):
    k, *switches = map(int, input().split())
    bulbs.append(sum(1 << (s - 1) for s in switches))
p = list(map(int, input().split()))

count = 0
for state in range(1 << N):
    if all(bin(state & bulb).count("1") % 2 == parity for bulb, parity in zip(bulbs, p)):
        count += 1
print(count)
```

計算量：O(2^N × M)

## 間違えやすいところ

- 全部 off（0）の状態も数えます。

## 覚えておきたいこと

スイッチの on/off は **bit全探索**。
