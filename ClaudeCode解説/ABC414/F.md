# ABC414 F - Jump Traveling

[問題ページ](https://atcoder.jp/contests/abc414/tasks/abc414_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点と残りの歩数ごとに、来た向きを2つまで覚える**

## 問題の要約

木の頂点 1 から、「ちょうど距離 K の頂点へ移動する」ことをくり返します。各頂点までの最小の回数を求めてください（N の合計は 2×10^5 以下、K ≤ 20）。

## 考え方

1回の移動は、「K 歩、**もどらずに**歩く」ことです。だから、状態は、(今の頂点, 今の移動の何歩目か, どこから来たか) です。K 歩歩き終わると、どの向きにも行けるようになります。

「どこから来たか」を全部覚えると、枝が多い頂点で、状態が増えすぎます。でも、同じ (頂点 v, 何歩目 j) に、

- 1回目に来たとき（p から）：p 以外の全部の隣へ進む
- 2回目に、**別の** p' から来たとき：残っているのは p の向きだけなので、p へだけ進む
- その後：もう全部の向きへ進んだので、何もしない

とすれば、全部の隣を見るのは1回だけです。全体で O(NK) になります。

K 歩目に着いたら、その頂点の答えを決め、どの向きにも行ける状態から始めます（1回だけでよい）。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
5 2
1 2
2 3
3 4
4 5
```

出力
```text
-1 1 -1 2
```

まっすぐな木で、2 ずつ進みます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        N, K = data[pos], data[pos + 1]
        pos += 2
        graph = [[] for _ in range(N)]
        for i in range(pos, pos + 2 * N - 2, 2):
            u, v = data[i] - 1, data[i + 1] - 1
            graph[u].append(v)
            graph[v].append(u)
        pos += 2 * N - 2
        ans = [-1] * N
        ans[0] = 0
        # first[j * N + v]: -1 = まだ、-2 = 全部の向きに進んだ、それ以外 = 1 回目に来た向き
        first = [-1] * (N * K)
        now = [0]  # K 歩目が終わった頂点
        turn = 0
        while now:
            turn += 1
            # 1 歩目
            vs, ps = [], []
            for v in now:
                for u in graph[v]:
                    vs.append(u)
                    ps.append(v)
            for j in range(1, K):
                new_vs, new_ps = [], []
                base = j * N
                for i in range(len(vs)):
                    v, p = vs[i], ps[i]
                    f = first[base + v]
                    if f == -1:
                        first[base + v] = p
                        for u in graph[v]:
                            if u != p:
                                new_vs.append(u)
                                new_ps.append(v)
                    elif f >= 0 and f != p:
                        first[base + v] = -2
                        new_vs.append(f)
                        new_ps.append(v)
                vs, ps = new_vs, new_ps
            now = []
            for v in vs:
                if ans[v] < 0:
                    ans[v] = turn
                    now.append(v)
        out.append(" ".join(map(str, ans[1:])))
    print("\n".join(out))


main()
```

計算量：O(NK)

## 間違えやすいところ

- 頂点と歩数だけで「見た」と判断すると、来た向きにもどる道を見落とします。

## 覚えておきたいこと

「もどれない」探索は、**来た向きを2種類まで**覚えれば十分。
