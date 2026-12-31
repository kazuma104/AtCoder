# ABC433 G - Substring Game

[問題ページ](https://atcoder.jp/contests/abc433/tasks/abc433_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列を、状態の図にまとめてゲームを解く**

## 問題の要約

空の文字列 T に、交互に1文字ずつ後ろに付けます。T が S の部分文字列でなくなる手は打てません。打てなくなった方の負けです。Alice（先手）と Bob のどちらが勝ちますか（|S| の合計は 4×10^5 以下）。

## 考え方

T ごとに、「次に付けられる文字」が決まるので、T を場所と考えると、**最後から逆に**勝ち負けを決められます。

- 行ける先に、「相手の負け」が1つでもあれば勝ち
- なければ負け

でも、部分文字列は `|S|²` 個くらいあります。

### 接尾辞オートマトン

S の中で現れる場所（終わりの位置の集合）がまったく同じ部分文字列は、次に付けられる文字も、その先も、全部同じです。だから、同じものをまとめて、1つの状態にできます。

まとめた図が**接尾辞オートマトン**です。状態は `2|S|` 個以下、矢印は `3|S|` 本以下で、S を左から1文字ずつ加えて作れます。

### 勝ち負け

矢印は、必ず「一番長い文字列」が長い状態へ向かいます。だから、長い順に状態を並べて、勝ち負けを決めればよいです。空の文字列の状態が「勝ち」なら Alice の勝ちです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
a
ab
```

出力
```text
Alice
Alice
```

2つ目は、最初に b を選べば、次に付けられる文字がありません。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    out = []
    for S in data[1:]:
        n = len(S)
        go = [0] * (26 * 2 * n)  # 矢印（0 は「なし」。最初の状態 0 に入る矢印はない）
        length = [0] * (2 * n)
        link = [-1] * (2 * n)
        size = 1
        last = 0
        for c in S:
            c -= 97
            v = size
            size += 1
            length[v] = length[last] + 1
            p = last
            while p >= 0 and go[26 * p + c] == 0:
                go[26 * p + c] = v
                p = link[p]
            if p < 0:
                link[v] = 0
            else:
                q = go[26 * p + c]
                if length[p] + 1 == length[q]:
                    link[v] = q
                else:  # q を2つに分ける
                    w = size
                    size += 1
                    length[w] = length[p] + 1
                    for k in range(26):
                        go[26 * w + k] = go[26 * q + k]
                    link[w] = link[q]
                    link[q] = link[v] = w
                    while p >= 0 and go[26 * p + c] == q:
                        go[26 * p + c] = w
                        p = link[p]
            last = v
        # 長い順に、勝ち負けを決める（長さごとに集める）
        head = [-1] * (n + 1)
        following = [-1] * size
        for v in range(size):
            following[v] = head[length[v]]
            head[length[v]] = v
        win = [False] * size
        for d in range(n, -1, -1):
            v = head[d]
            while v >= 0:
                for k in range(26 * v, 26 * v + 26):
                    u = go[k]
                    if u and not win[u]:
                        win[v] = True
                        break
                v = following[v]
        out.append("Alice" if win[0] else "Bob")
    print("\n".join(out))


main()
```

計算量：O(26 |S|)

## 間違えやすいところ

- 部分文字列を全部集合に入れると、個数が多すぎます。

## 覚えておきたいこと

全部の部分文字列の上のゲームや数え上げは、**接尾辞オートマトン**で状態を `2|S|` 個にまとめる。
