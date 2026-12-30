# ABC356 F - Distance Component Size Query

[問題ページ](https://atcoder.jp/contests/abc356/tasks/abc356_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：切れ目になる要素を、別の BIT で管理する**

## 問題の要約

集合 S に対して、「x があれば取り除き、なければ加える」「x が属する、差が K 以下でつながったかたまりの、要素の個数を答える」を Q 回行ってください。

- Q ≤ 2×10^5、値 ≤ 10^18

## 考え方

S を小さい順に並べると、かたまりは、隣同士の差が K より大きい所で切れます。

「1つ前の要素との差が K より大きい（または、前の要素がない）」要素を、**切れ目**と呼びます。切れ目は、かたまりの一番左の要素です。

### 2つの BIT

全部の質問を先に読んで、値を番号に直しておきます。そして、

- `elements`：S に入っている番号に 1
- `heads`：切れ目の番号に 1

という2つの **BIT** を持ちます。BIT では、「i 以下の個数」と「k 番目の場所」が、どちらも O(log Q) で分かります。

### 操作

- 加える・取り除く：直前と直後の要素を探し、x と、直後の要素が、切れ目かどうかを直す
- 答える：x 以下の切れ目の個数を b とすると、b 番目の切れ目が、かたまりの左の端。b + 1 番目の切れ目が、次のかたまりの始まり。その間の要素の個数を数える

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
7 5
1 3
1 10
2 3
1 7
2 3
1 10
2 7
```

出力
```text
1
3
2
```

3 と 10 は離れていますが、7 を加えると全部つながります。10 を取り除くと2個です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q, K = data[0], data[1]
    values = sorted(set(data[3::2]))
    number = {x: i + 1 for i, x in enumerate(values)}
    values = [0] + values
    n = len(values) - 1
    LOG = 1 << n.bit_length() - 1
    elements = [0] * (n + 1)
    heads = [0] * (n + 1)

    def add(bit, i, x):
        while i <= n:
            bit[i] += x
            i += i & -i

    def count(bit, i):  # i 以下の個数
        s = 0
        while i:
            s += bit[i]
            i &= i - 1
        return s

    def find(bit, k):  # k 番目の場所（なければ n + 1）
        p = 0
        step = LOG
        while step:
            if p + step <= n and bit[p + step] < k:
                p += step
                k -= bit[p]
            step >>= 1
        return p + 1

    inside = [False] * (n + 2)
    is_head = [False] * (n + 2)

    def set_head(i, flag):
        if is_head[i] != flag:
            is_head[i] = flag
            add(heads, i, 1 if flag else -1)

    out = []
    for q in range(2, 2 + 2 * Q, 2):
        i = number[data[q + 1]]
        if data[q] == 1:
            r = count(elements, i)
            if inside[i]:
                a = find(elements, r - 1) if r > 1 else 0
                b = find(elements, r + 1)
                inside[i] = False
                add(elements, i, -1)
                set_head(i, False)
                if b <= n:
                    set_head(b, a == 0 or values[b] - values[a] > K)
            else:
                a = find(elements, r) if r > 0 else 0
                b = find(elements, r + 1)
                inside[i] = True
                add(elements, i, 1)
                set_head(i, a == 0 or values[i] - values[a] > K)
                if b <= n:
                    set_head(b, values[b] - values[i] > K)
        else:
            c = count(heads, i)
            l = find(heads, c)
            r = find(heads, c + 1)
            out.append(count(elements, r - 1) - count(elements, l - 1))
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- x を加えると、x の直後の要素が切れ目でなくなることがあります。取り除くときは、その逆です。

## 覚えておきたいこと

並んだもののかたまりは、**切れ目（一番左の要素）**だけを管理する。
