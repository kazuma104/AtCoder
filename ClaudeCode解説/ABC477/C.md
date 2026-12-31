# ABC477 C - Range Search Query

[問題ページ](https://atcoder.jp/contests/abc477/tasks/abc477_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：T が始まる場所を、累積和で数える**

## 問題の要約

文字列 S, T があります。Q 個の質問ごとに、S の L〜R 文字目の中に、T が含まれるかを答えてください。

- |S| ≤ 4×10^5、|T| ≤ 10

## 考え方

先に、「S の i 文字目から T が始まるか」を全部の i について調べます。T は 10 文字以下なので、そのまま比べて十分に速いです。

L〜R の中に T が全部入るのは、始まりが **L 以上、`R − |T| + 1` 以下**のときです。

「始まる場所の個数」の累積和を作っておけば、その範囲に 1 つ以上あるかが、すぐに分かります。

## 小さい例で確認

入力
```text
3
abcabc
ca
1 6
1 3
3 4
```

出力
```text
Yes
No
Yes
```

ca は 3 文字目から始まります。

## コード

```python
import sys

data = sys.stdin.read().split()
S, T = data[1], data[2]
m = len(T)
count = [0]  # count[i] = 先頭 i か所のうち、T が始まる場所の個数
for i in range(len(S)):
    count.append(count[-1] + S.startswith(T, i))
out = []
for l, r in zip(map(int, data[3::2]), map(int, data[4::2])):
    e = r - m + 1
    out.append("Yes" if e >= l and count[e] > count[l - 1] else "No")
print("\n".join(out))
```

計算量：O(|S| |T| + Q)

## 間違えやすいところ

- 範囲が T より短いとき、累積和の引く向きが逆になります。先に確かめます。

## 覚えておきたいこと

「範囲の中にあるか」は、**始まる場所のしるしの累積和**。
