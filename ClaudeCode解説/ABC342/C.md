# ABC342 C - Many Replacement

[問題ページ](https://atcoder.jp/contests/abc342/tasks/abc342_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：26文字の行き先だけを更新する**

## 問題の要約

文字列 S に対して、「文字 c を全部 d に置きかえる」を Q 回行った後の S を答えてください。

- N, Q ≤ 2×10^5

## 考え方

毎回 S の全部を置きかえると、`N × Q` になります。

同じ文字は、いつも同じ文字に変わります。だから、「最初の文字 a が、今は何の文字か」の表を、**26文字分だけ**持てばよいです。

操作 (c, d) では、今の文字が c であるものを、全部 d に変えます。1回 26 回の計算です。

最後に、S の文字を、表を使って置きかえます。

## 小さい例で確認

入力
```text
7
atcoder
4
r a
t e
d v
a r
```

出力
```text
recover
```

a は r に、r は a を通って r に変わります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
S = input().strip()
letters = "abcdefghijklmnopqrstuvwxyz"
now = letters  # now[k] = 最初の k 番目の文字が、今は何か
for _ in range(int(input())):
    c, d = input().split()
    now = now.replace(c, d)
print(S.translate(str.maketrans(letters, now)))
```

計算量：O(N + 26 Q)

## 間違えやすいところ

- a → b、b → c と置きかえると、a も c になります。最初の文字だけを見て順に変えるとまちがえます。

## 覚えておきたいこと

全部を同じように変える操作は、**文字の種類ごとの行き先**だけを持つ。
