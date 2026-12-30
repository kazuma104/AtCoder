# ABC483 C - Second Choice Election

[問題ページ](https://atcoder.jp/contests/abc483/tasks/abc483_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞退で票が増えるのは、第二希望に選ばれた人だけ**

## 問題の要約

N 人の候補者と M 人の投票者がいて、投票者 i の第一希望は A_i、第二希望は B_i です。候補者 k だけが辞退すると、k が第一希望の人は第二希望に投票します。k = 1〜N のそれぞれで、当選者（得票が最大、同じなら番号が最小）を求めてください。

- N, M ≤ 2×10^5

## 考え方

だれも辞退しないときの票数を `count` とします。k が辞退すると、票が増えるのは、「k を第一希望とした人たちの、第二希望」だけです。ほかの候補者の票は変わりません。

だから、当選者の候補は、

- 票が変わらない人の中の一番：もとの順位で、k を除いて一番上の人（1位、k が1位なら2位）
- 票が増えた人たち

だけです。票が増えた人の人数は、全部の k で合わせても M 人以下なので、間に合います。

もとの1位の票が増えることもありますが、増えた後の値も候補に入るので、そのままで正しく求まります。

## 小さい例で確認

入力
```text
3 4
1 2
1 3
2 3
3 2
```

出力
```text
2
1
1
```

票は (2, 1, 1) です。1 が辞退すると 2 と 3 が 2 票ずつで、番号の小さい 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    count = [0] * (N + 1)
    second = [[] for _ in range(N + 1)]
    for a, b in zip(data[2::2], data[3::2]):
        count[a] += 1
        second[a].append(b)
    order = sorted(range(1, N + 1), key=lambda i: (-count[i], i))
    for k in range(1, N + 1):
        i = order[1] if order[0] == k else order[0]
        best = (-count[i], i)
        for b in second[k]:
            count[b] += 1
        for b in second[k]:
            best = min(best, (-count[b], b))
        for b in second[k]:
            count[b] -= 1
        print(best[1])


main()
```

計算量：O(N log N + M)

## 間違えやすいところ

- 増やした票は、次の k の前に、もとにもどします。

## 覚えておきたいこと

「1つだけ変える」問題は、**変わる部分だけ計算し、変わらない部分は一番上を使う**。
