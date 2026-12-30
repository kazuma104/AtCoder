# ABC399 E - Replace

[問題ページ](https://atcoder.jp/contests/abc399/tasks/abc399_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字の変わり方を矢印にして、輪を数える**

## 問題の要約

文字列 S に、「文字 x を全部 y に置きかえる」をくり返して T にします。最小の回数を求めてください（できなければ −1）。

- N ≤ 2×10^5

## 考え方

S の文字 x が、T で文字 y になるとき、矢印 `x → y` を引きます。同じ x から違う y へ矢印が出ていれば、できないので −1 です。

x ≠ y の矢印は、それぞれ最低1回の操作が必要です。輪になっていない部分は、先の方から順に置きかえれば、ちょうど1回ずつで済みます。

### 輪

`a → b → a` のような輪は、a を b にすると、元の b と混ざってしまいます。

- 輪の外から、輪に入ってくる矢印があるとき（例：c → a）：同じ a になるものの c と b を、先に b → c とまとめてしまえば、輪が切れる。回数は増えない
- なければ、使っていない文字に一度逃がすので、**1回余分**にかかる

ただし、T に 26 種類の文字が全部使われていると、逃がす場所がないので、S = T でない限り −1 です。

## 小さい例で確認

入力
```text
4
afbfda
bkckbb
```

出力
```text
4
```

矢印は a→b、f→k、b→c、d→b の4本で、輪はありません。

## コード

```python
N = int(input())
S = input()
T = input()


def solve():
    if S == T:
        return 0
    to = {}
    for x, y in set(zip(S, T)):
        if x in to:
            return -1
        to[x] = y
    if len(set(to.values())) == 26:
        return -1
    ans = sum(1 for x in to if to[x] != x)
    incoming = {}
    for x in to:
        incoming[to[x]] = incoming.get(to[x], 0) + 1
    # 外から入ってこない輪を数える
    seen = set()
    for s in to:
        path = []
        v = s
        while v in to and v not in seen:
            seen.add(v)
            path.append(v)
            v = to[v]
        if v in path:
            cycle = path[path.index(v):]
            if len(cycle) > 1 and all(incoming[c] == 1 for c in cycle):
                ans += 1
    return ans


print(solve())
```

計算量：O(N)

## 間違えやすいところ

- 26 文字が全部入れかわるときは、逃がす文字がないのでできません。

## 覚えておきたいこと

「全部置きかえる」問題は、**文字から文字への矢印**を書いて、輪があるかを見る。
