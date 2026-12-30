# ABC355 E - Guess the Sum

[問題ページ](https://atcoder.jp/contests/abc355/tasks/abc355_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間を矢印と見て、最短の道を探す**

## 問題の要約

長さ 2^N の数列（隠されている）の、L〜R 番目の合計を100で割った余りを求めます。質問では、`[2^i j, 2^i (j+1))` という形の区間の合計を聞けます。必要な最小の回数で求めてください（ジャッジと対話する問題）。

- N ≤ 18

## 考え方

足すだけではなく、**引くこと**もできるので、「大きめに聞いて、余分を引く」方が少ないことがあります。

累積和を考えます。`P_k` = 先頭 k 個の合計とすると、ほしいのは `P_{R+1} − P_L` です。区間 [l, r) を聞くと、`P_r − P_l` が分かります。

0 〜 2^N を頂点とし、聞ける区間 [l, r) を、l と r をつなぐ辺と考えます。すると、**L から R + 1 への最短の道**に沿って聞けば、それが最小の回数です。左から右へ進むときは足し、右から左へ進むときは引きます。

頂点 v から出る辺は、v を割り切る 2^i について `v ± 2^i` です。幅優先探索で最短の道を求めます。

## 小さい例で確認

```text
（省略）対話形式の問題です。
```

L = 1、R + 1 = 6 なら、1 → 2 → 4 → 6 と進み、3回聞きます。

## コード

```python
def main():
    N, L, R = map(int, input().split())
    R += 1
    size = 1 << N
    before = [-1] * (size + 1)
    before[L] = L
    queue = [L]
    for v in queue:
        if v == R:
            break
        step = 1
        while step <= size and v % step == 0:
            for u in (v - step, v + step):
                if 0 <= u <= size and before[u] < 0:
                    before[u] = v
                    queue.append(u)
            step *= 2
    path = [R]
    while path[-1] != L:
        path.append(before[path[-1]])
    path.reverse()
    total = 0
    for a, b in zip(path, path[1:]):
        l, r = min(a, b), max(a, b)
        i = (r - l).bit_length() - 1
        print("?", i, l >> i, flush=True)
        x = int(input())
        total += x if a < b else -x
    print("!", total % 100, flush=True)


main()
```

計算量：O(2^N)

## 間違えやすいところ

- 足すだけの分け方では、最小の回数にならないことがあります。

## 覚えておきたいこと

区間の合計の質問は、**累積和の2点をつなぐ辺**と見る。最小の回数は最短の道。
