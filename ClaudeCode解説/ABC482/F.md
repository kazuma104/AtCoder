# ABC482 F - Mod M Divisor

[問題ページ](https://atcoder.jp/contests/abc482/tasks/abc482_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数ごとに、掛け算でできる輪の上を進む**

## 問題の要約

N と M があります。k = 0〜M−1 のそれぞれで、「N^t の約数 x で、M で割った余りが k のもの」があるような、最小の正の整数 t を求めてください（なければ −1）。

- N ≤ 10^14、M ≤ 4×10^5

## 考え方

### 素数ごとに分ける

`N = Π p_i^{a_i}` とすると、N^t の約数は `Π p_i^{e_i}`（`e_i ≤ t a_i`）です。必要な t は `max_i ⌈e_i ÷ a_i⌉` です。

素数を1つずつ加える DP をします。`d[k]` = 今までの素数だけで余り k を作るときの、t の最小とすると、素数 p を加えると、

```
new[ p^e × x mod M ] = min( max(d[x], ⌈e ÷ a⌉) )
```

### 輪の上での計算

`x → p x mod M` をくり返すと、いつか**輪**に入ります。輪の上を順に進み、「出発点 i を使うと、`max(d_i, ⌈進んだ回数 ÷ a⌉)`」の最小を、場所ごとに求めます。

出発点の候補を、古い順に持ちます。

- 新しくて、d も小さい（同じ）候補があれば、古い方はいらない。だから、残る候補は、古いほど d が小さい
- 一番古い候補の `⌈進んだ回数 ÷ a⌉` が、次の候補の d 以上になったら、古い方はもういらない

すると、いつも**一番古い候補**が最善です。どの候補も1回入って1回出るだけなので、輪を2周すれば、O(M) で終わります。

### 輪に入る前

M が p で L 回割り切れるとき、L 回以下の移動で輪に入ります。輪の外の点からは、1つずつ進めて、輪の外の点を直します。輪に入ったら、「入った場所と、それまでの回数 e」を記録し、輪の計算のときに、e 回前に出発した候補として加えます。

L の合計は 18 以下なので、ここも十分に速いです。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 6
```

出力
```text
-1
1
1
-1
2
-1
```

2 のべき乗は 1, 2, 4, 2, … で、4 には t = 2 が必要です。

## コード

```python
def main():
    N, M = map(int, input().split())
    factors = []
    x = N
    p = 2
    while p * p <= x:
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            factors.append((p, a))
        p += 1 if p == 2 else 2
    if x > 1:
        factors.append((x, 1))
    INF = 1 << 60
    d = [INF] * M
    d[1 % M] = 0
    for p, a in factors:
        L = 0
        block = 1  # p の L 乗。block の倍数が、輪の上の点
        while M // block % p == 0:
            block *= p
            L += 1
        step = p % M
        new = d[:]
        entry = {}  # 輪に入る場所と回数ごとの、d の最小
        if L:
            for x in range(M):
                t = d[x]
                if t == INF or x % block == 0:
                    continue
                y = x
                for e in range(1, L + 1):
                    y = y * step % M
                    if y % block == 0:
                        key = y * 20 + e
                        if t < entry.get(key, INF):
                            entry[key] = t
                        break
                    s = (e + a - 1) // a
                    if s < t:
                        s = t
                    if s < new[y]:
                        new[y] = s
        seen = [False] * M
        for start in range(0, M, block):
            if seen[start]:
                continue
            cycle = []
            x = start
            while not seen[x]:
                seen[x] = True
                cycle.append(x)
                x = x * step % M
            at, value = [], []  # 候補の出発した時刻と d
            head = 0
            now = 0
            for _ in range(2):
                for x in cycle:
                    for e in range(L, -1, -1):
                        t = entry.get(x * 20 + e, INF) if e else d[x]
                        if t == INF:
                            continue
                        i = now - e
                        kept = []  # i より後に出発した候補
                        while len(at) > head and at[-1] > i:
                            kept.append((at.pop(), value.pop()))
                        if not kept or kept[-1][1] > t:
                            while len(at) > head and value[-1] >= t:
                                at.pop()
                                value.pop()
                            at.append(i)
                            value.append(t)
                        while kept:
                            i, t = kept.pop()
                            at.append(i)
                            value.append(t)
                    if len(at) > head:
                        s = (now - at[head] + a - 1) // a
                        while head + 1 < len(at) and s >= value[head + 1]:
                            head += 1
                            s = (now - at[head] + a - 1) // a
                        if s < value[head]:
                            s = value[head]
                        if s < new[x]:
                            new[x] = s
                    now += 1
        d = new
    print("\n".join([str(max(t, 1)) if t < INF else "-1" for t in d]))


main()
```

計算量：O(√N + 素数の種類 × M)

## 間違えやすいところ

- t は正の整数なので、x = 1 だけで作れる余りも、答えは 1 です。

## 覚えておきたいこと

素数ごとに独立な指数は、**1つずつ加える DP**。掛け算のくり返しは、輪の上を進むことと同じ。
