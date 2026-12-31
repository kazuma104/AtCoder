# ABC461 E - E-liter

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列の「最後に塗った時刻」をくらべる**

## 問題の要約

N×N の白いマス目に、「R 行目を全部黒く塗る」「C 列目を全部白く塗る」を Q 回行います。毎回、黒いマスの個数を答えてください。

- N, Q ≤ 3×10^5

## 考え方

マス (i, j) の色は、i 行目を最後に塗った時刻と、j 列目を最後に塗った時刻の、**遅い方**で決まります。

### 行 R を黒く塗る

この行は、N マス全部が黒になります。増えるのは、今まで白だったマスです。前に R を塗った時刻を t とすると、白いのは、「t より**後**に塗られた列」のマスです（R をまだ塗っていなければ、N マス全部が白）。

### 列 C を白く塗る

減るのは、今まで黒だったマスです。前に C を塗った時刻を t とすると、「t より後に塗られた行」の個数です（まだなら t = 0）。

「最後に塗った時刻が t より後の、列（行）の個数」は、時刻を場所にした **BIT** を2つ使えば求まります。塗るたびに、前の時刻から消して、今の時刻に加えます。

## 小さい例で確認

入力
```text
3 4
1 1
2 2
1 1
2 2
```

出力
```text
3
2
3
2
```

3 回目は、2 列目の白だけがもどります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    last = [[0] * (N + 1), [0] * (N + 1)]  # 行、列を最後に塗った時刻
    bits = [[0] * (Q + 1), [0] * (Q + 1)]
    painted = [0, 0]  # 塗られたことのある行、列の個数
    black = 0
    out = []
    for time in range(1, Q + 1):
        k, x = data[2 * time] - 1, data[2 * time + 1]
        # 前に塗った時刻より後に塗られた、逆の種類の個数
        t = last[k][x]
        n = painted[1 - k]
        bit = bits[1 - k]
        i = t
        while i:
            n -= bit[i]
            i &= i - 1
        if k == 0:
            black += n if t else N
        else:
            black -= n
        bit = bits[k]
        if t:
            while t <= Q:
                bit[t] -= 1
                t += t & -t
        else:
            painted[k] += 1
        last[k][x] = time
        i = time
        while i <= Q:
            bit[i] += 1
            i += i & -i
        out.append(black)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- 最初は白なので、塗ったことのない行は、全部のマスが白です。

## 覚えておきたいこと

上書きの問題は、**最後に塗った時刻**だけを覚えて、時刻をくらべる。
