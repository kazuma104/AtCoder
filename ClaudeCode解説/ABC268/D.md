# ABC268 D - Unique Username

[問題ページ](https://atcoder.jp/contests/abc268/tasks/abc268_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：候補を順に作り、使われていないものを探す**

## 問題の要約

N 個の文字列を好きな順に並べ、間に1個以上の `_` を入れてつなげた、3〜16文字の文字列を作ります。M 個の「使用済み」の文字列のどれとも違うものを1つ答えてください（なければ −1）。

- N ≤ 8、M ≤ 10^5

## 考え方

作れる文字列を、順に全部試します（**深さ優先探索**）。

「全部」は多そうですが、使用済みは M ≤ 10^5 個しかありません。違う文字列を順に作っていけば、多くても `M + 1` 個目には、使われていないものが見つかります。だから、見つかったらすぐに終わればよいです。

### 作り方

文字の合計の長さから、余分に入れられる `_` の個数が分かります：`16 − (文字の合計) − (N − 1)`。

「どの文字列を使ったか」「余分な `_` があと何個使えるか」を持って、文字列を1つずつ後ろに付けていきます。使用済みの文字列は集合（set）に入れておきます。

## 小さい例で確認

入力
```text
2 2
ab
c
ab_c
c_ab
```

出力
```text
ab__c
```

`_` を2個にすると、使われていません。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N, M = int(data[0]), int(data[1])
    S = data[2:2 + N]
    used_names = set(data[2 + N:])
    extra = 16 - sum(map(len, S)) - (N - 1)  # 余分に入れられる _ の数

    def search(name, rest, extra):  # rest = まだ使っていない文字列
        if not rest:
            if len(name) >= 3 and name not in used_names:
                return name
            return None
        for i in range(len(rest)):
            others = rest[:i] + rest[i + 1:]
            if name == "":
                found = search(rest[i], others, extra)
                if found:
                    return found
            else:
                for k in range(extra + 1):
                    found = search(name + "_" * (k + 1) + rest[i], others, extra - k)
                    if found:
                        return found
        return None

    print(search("", S, extra) or -1)


main()
```

計算量：O(M × N くらい)

## 間違えやすいところ

- 3文字より短いものは使えません。
- N = 1 のときは、`_` を入れる場所がありません。

## 覚えておきたいこと

「使われていないものを1つ」は、候補が多くても、**使用済みの数 + 1 個試せば見つかる**。
