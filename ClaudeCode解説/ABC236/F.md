# ABC236 F - Spices

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：安い順に、新しいものだけ買う**

## 問題の要約

スパイス 1 〜 2^N−1 があり、値段は c_i です。買ったものの XOR で、1 〜 2^N−1 の全部の辛さを作れるようにする最小の金額を求めてください。

- N ≤ 16

## 考え方

全部の辛さを作るには、**N 個の「独立な」スパイス**が必要で、それで十分です。独立とは、「ほかのものの XOR では作れない」ことです。

最小の金額は、クラスカル法と同じ貪欲法で求まります。

1. **安い順**に見る
2. 今までに買ったものの XOR で作れるなら、買わない
3. 作れないなら買う

作れるかどうかは、**基底**で調べます。買ったものを「一番上のビットが違う」形で持っておき、大きい方から `min(x, x XOR b)` としていくと、最後に 0 になれば作れます。

## 小さい例で確認

入力
```text
2
4 5 3
```

出力
```text
7
```

3（3円）と 1（4円）を買えば、1 XOR 3 = 2 も作れます。

## コード

```python
N = int(input())
C = list(map(int, input().split()))
order = sorted((c, i) for i, c in enumerate(C, 1))
basis = []
total = 0
for c, x in order:
    for b in basis:
        x = min(x, x ^ b)
    if x > 0:  # 今までのものでは作れない
        basis.append(x)
        basis.sort(reverse=True)
        total += c
        if len(basis) == N:
            break
print(total)
```

計算量：O(2^N × N)

## 間違えやすいところ

- 同じものを2回使うと消えるので、「1つずつ選んだ XOR」だけを考えれば十分です。

## 覚えておきたいこと

「独立なものを安く集める」は、**安い順の貪欲法**（最小全域木と同じ）。
