# ABC462 F - More ABC

[問題ページ](https://atcoder.jp/contests/abc462/tasks/abc462_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残した文字の連続の長さを、状態に入れる**

## 問題の要約

文字列 S の何文字かを変えて、部分文字列 ABC の個数を、ちょうど K 個増やします。変える文字数の最小を求めてください（できなければ −1。長さの合計は 3×10^5 以下）。

- K ≤ 10

## 考え方

最後の文字列で、ABC になる場所（重ならない）を選びます。

- 場所 [i, i + 2] を ABC にする：コストは、違っている文字の個数
- それ以外の文字は、そのまま残す

もとからある ABC は、残っていれば数に入り、選んだ場所と一部が重なれば、こわれます。

### DP

左から、「1文字を残す」か「3文字を ABC にする」かを決めます。

- `d` = （ここまでにできた ABC の個数） − （ここまでに、もとからあった ABC の個数）
- `r` = 最後に ABC にした後、続けて残した文字数（0, 1, 2, 3 以上）

1文字を残して、もとの ABC がここで終わるとき、

- r が 3 以上（3 文字とも残した）なら、無事なので、d は変わらない
- そうでなければ、こわれているので、d が 1 減る

3文字を ABC にするときは、d が 1 増え、その3文字の中で終わる、もとの ABC の分だけ減ります。

d は −1 〜 K + 1 の範囲だけで十分です（1つ選ぶと、こわすのは後ろの1つまで）。最後に d = K となる最小のコストが答えです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
ABCXXX 1
XABCX 1
ABAB 1
```

出力
```text
3
-1
1
```

2つ目は 5 文字なので、ABC は 2 個入りません。

## コード

```python
import sys


def main():
    INF = 1 << 30
    data = sys.stdin.read().split()
    out = []
    for q in range(1, len(data), 2):
        S, K = data[q], int(data[q + 1])
        n = len(S)
        w = K + 4  # d + 1 を 0 〜 K + 2 で持つ（1 つ余裕を取る）
        # dp[4 つの r を並べた、長さ 4 w の列]
        start = [INF] * (4 * w)
        start[3 * w + 1] = 0  # 最初は「3 文字以上残した」と同じ
        line = [start, [INF] * (4 * w), [INF] * (4 * w), [INF] * (4 * w)]
        end = [0] * (n + 3)  # もとの ABC がここで終わるか
        i = S.find("ABC")
        while i >= 0:
            end[i + 2] = 1
            i = S.find("ABC", i + 1)
        for i in range(n):
            now, nxt, far = line[0], line[1], line[3]
            e = end[i]
            # 1 文字を残す
            for r in range(4):
                s = r + 1 if r < 3 else 3
                lose = e if s < 3 else 0
                p, t = r * w, s * w - lose
                for d in range(lose, w):
                    x = now[p + d]
                    if x < nxt[t + d]:
                        nxt[t + d] = x
            # 3 文字を ABC にする
            if i + 2 < n:
                cost = (S[i] != "A") + (S[i + 1] != "B") + (S[i + 2] != "C")
                up = 1 - e - end[i + 1] - end[i + 2]
                for d in range(w - 1):
                    x = now[d]
                    for y in (now[w + d], now[2 * w + d], now[3 * w + d]):
                        if y < x:
                            x = y
                    if x + cost < far[d + up]:
                        far[d + up] = x + cost
            for d in range(4 * w):
                now[d] = INF
            line = [line[1], line[2], line[3], now]
        ans = min(line[0][K + 1::w])
        out.append(ans if ans < INF else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(|S| × K)

## 間違えやすいところ

- もとの ABC をそのまま「選ぶ」と、コスト 0 で、d は変わりません。

## 覚えておきたいこと

「ちょうど K 個増やす」は、**増えた数を状態にした DP**。こわれたかどうかを知るための情報（続けて残した長さ）も入れる。
