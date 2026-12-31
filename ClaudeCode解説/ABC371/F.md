# ABC371 F - Takahashi in Narrow Road

[問題ページ](https://atcoder.jp/contests/abc371/tasks/abc371_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号の分だけずらして、同じ値のかたまりで動かす**

## 問題の要約

一直線の道に、N 人が左から順に並んでいます（追いこせず、同じ場所にも入れない）。「T_i 番目の人が座標 G_i に行く」という用事を Q 個、順番に済ませるための、移動の合計の最小を求めてください。

- N, Q ≤ 2×10^5

## 考え方

### ずらす

`Y_i = X_i − i` とすると、「となりと同じ場所に入れない（X_i < X_{i+1}）」が「`Y_i ≤ Y_{i+1}`」に変わります。つまり、Y は、同じでもよい、減らない列です。

T 番目の人が G に行くとき、`g = G − T` とします。

- 右へ行く（g が大きい）：T 以後の人のうち、`Y < g` の人を、全員 g まで押す
- 左へ行く：T 以前の人のうち、`Y > g` の人を、全員 g まで押す

### かたまりで持つ

押された人は、全員が同じ値 g になります。そこで、「同じ値の、連続する人」をかたまりとして持ちます。

1回の用事で新しくできるかたまりは2個以下で、ほかは、のみこまれて消えるだけです。だから、のみこむ回数は、全部で O(N + Q) です。

T 番目の人のかたまりを探すのには、かたまりの始まりに 1 を立てた **BIT** を使います。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
10 20 30 40 50
4
3 45
4 20
1 35
2 60
```

出力
```text
239
```

公式の例と同じです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    value = [0] + [data[i] - i for i in range(1, N + 1)] + [0]  # かたまりの値（始まりの番号で）
    end = list(range(N + 2))  # かたまりの終わり
    begin = [True] * (N + 2)  # かたまりの始まりか
    bit = [i & -i for i in range(N + 1)]
    LOG = 1 << N.bit_length() - 1

    def add(i, x):
        while i <= N:
            bit[i] += x
            i += i & -i

    def find(i):  # i 番目の人のかたまりの始まり
        if begin[i]:
            return i
        k = 0
        while i:
            k += bit[i]
            i &= i - 1
        p = 0
        step = LOG
        while step:
            if p + step <= N and bit[p + step] < k:
                p += step
                k -= bit[p]
            step >>= 1
        return p + 1

    def set_begin(i):
        if not begin[i]:
            begin[i] = True
            add(i, 1)

    def remove_begin(i):
        if begin[i]:
            begin[i] = False
            add(i, -1)

    ans = 0
    for q in range(N + 2, len(data), 2):
        t, g = data[q], data[q + 1]
        g -= t
        s = find(t)
        v = value[s]
        if v == g:
            continue
        e = end[s]
        if v < g:  # 右へ：t 以後
            if s < t:
                end[s] = t - 1
                set_begin(t)
            ans += (e - t + 1) * (g - v)
            while e < N and value[e + 1] < g:
                s = e + 1
                e = end[s]
                ans += (e - s + 1) * (g - value[s])
                remove_begin(s)
            value[t] = g
            end[t] = e
        else:  # 左へ：t 以前
            if t < e:
                set_begin(t + 1)
                value[t + 1] = v
                end[t + 1] = e
            ans += (t - s + 1) * (v - g)
            while s > 1:
                p = find(s - 1)
                if value[p] <= g:
                    break
                ans += (s - p) * (value[p] - g)
                remove_begin(s)
                s = p
            value[s] = g
            end[s] = t
    print(ans)


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 「同じ場所に入れない」ままで考えると、押された人の場所が1つずつずれて、扱いにくいです。

## 覚えておきたいこと

「となりと 1 以上はなれる」は、**番号の分を引く**と「減らない」になる。まとめて同じ値になるものは、かたまりで持つ。
