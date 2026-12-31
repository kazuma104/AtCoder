# ABC452 C - Fishbones

[問題ページ](https://atcoder.jp/contests/abc452/tasks/abc452_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「長さと場所」ごとに、使える文字を調べておく**

## 問題の要約

魚の骨の形に、文字列を書きます。脊椎の文字列は長さ N、肋骨 i の文字列は長さ A_i で、肋骨 i の B_i 文字目は、脊椎の i 文字目と同じでなければなりません。書く文字列は全部、S_1〜S_M のどれか（同じものを使ってもよい）です。それぞれの S_j を脊椎に書けるかどうかを答えてください。

- N ≤ 10、M ≤ 2×10^5、長さは 10 以下

## 考え方

脊椎を決めると、肋骨は1本ずつ**独立**に選べます。肋骨 i を選べるのは、「長さが A_i で、B_i 文字目が（脊椎の i 文字目）である文字列」が、S の中にあるときです。

だから、先に「長さ a の文字列の、b 文字目に出てくる文字」の集合を、肋骨ごとに作っておきます。そうすれば、脊椎1つにつき N 回調べるだけで済みます。

## 小さい例で確認

入力
```text
2
2 1
3 3
4
ab
ba
abc
xyb
```

出力
```text
Yes
No
No
No
```

脊椎 ab は、肋骨 1 が ab（1 文字目が a）、肋骨 2 が xyb（3 文字目が b）です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    ribs = [(int(data[1 + 2 * i]), int(data[2 + 2 * i]) - 1) for i in range(N)]
    words = data[2 + 2 * N:]
    usable = [{s[b] for s in words if len(s) == a} for a, b in ribs]
    for s in words:
        ok = len(s) == N and all(c in u for c, u in zip(s, usable))
        print("Yes" if ok else "No")


main()
```

計算量：O(N M)

## 間違えやすいところ

- 脊椎の長さは、ちょうど N でなければなりません。

## 覚えておきたいこと

条件が独立なら、**先に表を作って**、1つずつ調べる。
