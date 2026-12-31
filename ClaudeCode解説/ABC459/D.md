# ABC459 D - Adjacent Distinct String

[問題ページ](https://atcoder.jp/contests/abc459/tasks/abc459_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：多い文字から、1つおきに置く**

## 問題の要約

文字列 S の文字を並べ替えて、どの隣り合う2文字も違うようにできるかを判定し、できるなら1つ出力してください（長さの合計は 10^6 以下）。

## 考え方

同じ文字が、`⌈n ÷ 2⌉` 個より多いと、どう並べても隣り合ってしまいます。それ以下なら、必ずできます。

### 並べ方

文字を、**個数の多い順**に、同じ文字をまとめて並べます。これを、

- まず、0, 2, 4, … 番目に
- 次に、1, 3, 5, … 番目に

と、順に置きます。

同じ文字は続けて置くので、1つおきになります。隣り合うかもしれないのは、偶数番目の終わりから奇数番目の始めにまたがる文字だけですが、その文字が隣り合うには、`n ÷ 2` 個より多く必要です。一番多い文字を最初に置くので、そうなりません。

## 小さい例で確認

入力
```text
2
aabbb
aaab
```

出力
```text
Yes
babab
No
```

b を 0, 2, 4 番目、a を 1, 3 番目に置きます。

## コード

```python
import sys


def main():
    out = []
    for S in sys.stdin.read().split()[1:]:
        n = len(S)
        letters = sorted(set(S), key=S.count, reverse=True)
        if S.count(letters[0]) > (n + 1) // 2:
            out.append("No")
            continue
        line = "".join([c * S.count(c) for c in letters])
        ans = [""] * n
        half = (n + 1) // 2
        ans[::2] = line[:half]
        ans[1::2] = line[half:]
        out.append("Yes")
        out.append("".join(ans))
    print("\n".join(out))


main()
```

計算量：O(26 × 長さの合計)

## 間違えやすいところ

- 多い順に並べないと、またがる文字が隣り合うことがあります。

## 覚えておきたいこと

「同じものが隣り合わない」並べ方は、**多い順に、1つおきに**。
