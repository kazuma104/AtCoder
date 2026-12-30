# ABC322 E - Product Development

[問題ページ](https://atcoder.jp/contests/abc322/tasks/abc322_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：パラメーターの値の組を状態にする**

## 問題の要約

K 個のパラメーターを全部 P 以上にします。開発案 i は、コスト C_i で、パラメーター j を A_{i,j} 上げます（1回だけ使える）。最小のコストを求めてください（無理なら −1）。

- N ≤ 100、K, P ≤ 5

## 考え方

パラメーターは P 以上なら十分なので、P をこえたら P と同じとみなします。すると、値の組は、多くても `6^5` = 7776 通りしかありません。

`dp[値の組]` = その状態にする最小のコスト、とします。開発案を1つずつ見て、「使う」「使わない」の両方を試します。

`100 × 7776 × 5` = 約400万回です。

状態は辞書（dict）で持ち、値の組をタプルで表します。

## 小さい例で確認

入力
```text
4 3 5
5 3 0 2
3 1 2 3
3 2 4 0
1 0 1 4
```

出力
```text
9
```

1, 3, 4 番目の案を使うと (5, 5, 6) になります。

## コード

```python
def main():
    N, K, P = map(int, input().split())
    dp = {(0,) * K: 0}
    for _ in range(N):
        c, *A = map(int, input().split())
        new = dict(dp)
        for state, cost in dp.items():
            t = tuple([min(P, s + a) for s, a in zip(state, A)])
            if new.get(t, 10**18) > cost + c:
                new[t] = cost + c
        dp = new
    print(dp.get((P,) * K, -1))


main()
```

計算量：O(N × (P + 1)^K × K)

## 間違えやすいところ

- 同じ案を2回使わないように、古い dp から新しい dp を作ります。

## 覚えておきたいこと

「〜以上ならよい」値は、**上限で止めれば**、状態が少なくなる。
