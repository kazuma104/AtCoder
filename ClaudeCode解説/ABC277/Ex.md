# ABC277 Ex - Constrained Sums

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：範囲をせばめながら、2つの選び方を同時に試す**

## 問題の要約

0 以上 M 以下の整数の列 X で、Q 個の条件 `L_i ≤ X_{A_i} + X_{B_i} ≤ R_i` を全部満たすものを1つ作ってください（なければ −1）。

- N, Q ≤ 10^4、M ≤ 100

## 考え方

### 範囲をせばめる

それぞれの X について、今考えられる範囲 `[lo, hi]` を持ちます。条件 `L ≤ X_a + X_b ≤ R` から、

```
X_b ≥ L − hi_a、X_b ≤ R − lo_a
```

が分かるので、a の範囲がせまくなったら、相手の b の範囲もせばめます。これを、変化がなくなるまで続けます。範囲が空になったら**矛盾**です。

### 1つずつ決める

まだ決まっていない X があれば、「X ≤ 真ん中」か「X > 真ん中」のどちらかを仮に決めて、範囲をせばめていきます。

この問題は **2-SAT**（「A または B」の形の条件だけの問題）と同じ形をしているので、大事な性質があります。

> 仮に決めて、矛盾せずに広がりきったら、**そのまま確定してよい**。

だから、後でやり直す必要はありません。

### 同時に試す

片方を試して矛盾すると、その計算はむだになります。むだが多くならないように、2つの選び方を**1歩ずつ交互に**進め、先に終わった方を採用します。すると、むだは採用した分の計算と同じくらいで済みます。範囲がせまくなる回数は、全部で `N × M` 回までなので、全体で `O(QM)` です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 2
1 2 2 3
1 1 4 6
```

出力
```text
2 0
```

2番目の条件から X_1 は 2 以上です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    lo = [0] * N
    hi = [M] * N
    graph = [[] for _ in range(N)]
    for i in range(Q):
        a, b, L, R = data[3 + 4 * i:7 + 4 * i]
        a -= 1
        b -= 1
        if a == b:  # 2X が L 以上 R 以下
            lo[a] = max(lo[a], (L + 1) // 2)
            hi[a] = min(hi[a], R // 2)
        else:
            graph[a].append((b, L, R))
            graph[b].append((a, L, R))

    # changed（頂点 → 範囲）から広げる。途中は 0、矛盾は -1、終わったら範囲の辞書を返す
    def spread(changed):
        stack = list(changed)
        while stack:
            v = stack.pop()
            low, high = changed[v]
            if low > high:
                yield -1
                return
            for u, L, R in graph[v]:
                a, b = changed[u] if u in changed else (lo[u], hi[u])
                c = L - high if L - high > a else a
                d = R - low if R - low < b else b
                if c > d:
                    yield -1
                    return
                if c != a or d != b:
                    changed[u] = (c, d)
                    stack.append(u)
                yield 0
        yield changed

    def fix(changed):
        for v, (low, high) in changed.items():
            lo[v] = low
            hi[v] = high

    for result in spread({v: (lo[v], hi[v]) for v in range(N)}):
        pass
    if result == -1:
        print(-1)
        return
    fix(result)

    for v in range(N):
        while lo[v] < hi[v]:
            mid = (lo[v] + hi[v]) // 2
            tasks = [spread({v: (lo[v], mid)}), spread({v: (mid + 1, hi[v])})]
            done = False
            while not done:  # 2 つを 1 歩ずつ進める
                for task in list(tasks):
                    result = next(task)
                    if result == -1:
                        tasks.remove(task)
                    elif result != 0:
                        fix(result)
                        done = True
                        break
                if not tasks:
                    print(-1)
                    return
    print(*lo)


main()
```

計算量：O(QM)

## 間違えやすいところ

- A_i と B_i が同じこともあります。そのときは 2X の条件です。

## 覚えておきたいこと

2-SAT の形の問題は、「仮に決めて矛盾しなければ確定」。**両方を交互に進める**と、むだが少ない。
