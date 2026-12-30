# ABC287 E - Karuta

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書順に並べると、似たものが隣に来る**

## 問題の要約

N 個の文字列があります。それぞれの文字列について、ほかの文字列との「先頭から同じ文字が続く長さ」の最大値を求めてください。

- N ≤ 5×10^5、長さの合計 ≤ 5×10^5

## 考え方

全部の組をくらべると多すぎます。

文字列を**辞書順に並べる**と、先頭がよく似たものは近くに集まります。実は、先頭の一致が一番長い相手は、必ず**すぐ前かすぐ後ろ**にいます（離れるほど、一致する長さは短くなるか同じになるから）。

だから、並べた後で隣同士だけをくらべればよいです。くらべる回数は、合計で文字列の長さの合計くらいです。

## 小さい例で確認

入力
```text
3
abc
abbc
acbc
```

出力
```text
2
2
1
```

並べると abbc, abc, acbc です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = data[1:]
    order = sorted(range(N), key=S.__getitem__)
    ans = [0] * N
    for i, j in zip(order, order[1:]):
        a, b = S[i], S[j]
        n = 0
        for x, y in zip(a, b):
            if x != y:
                break
            n += 1
        ans[i] = max(ans[i], n)
        ans[j] = max(ans[j], n)
    print("\n".join(map(str, ans)))


main()
```

計算量：O(L log N)（L は長さの合計）

## 間違えやすいところ

- 答えは、並べる前の順番で出力します。

## 覚えておきたいこと

「先頭が一番長く一致する相手」は、**辞書順に並べた隣**にいる。
